"""Non-privileged spawned reader; no journal mutations and only GET Graph methods."""
import copy
import time
import hashlib
import json
import os
from pathlib import Path
import tempfile
from app.graph import GraphError, operator_client
from app.graph_mail import Mailbox
from app.processing_graph import JournalMailbox
from app.storage_plan import digest

MAX_BYTES=26214400


class ReadOnlyGraph:
    def __init__(self, client, *, message_id=None):
        self._client=client
        self._metadata={}
        self._cache_urls=set()
        if message_id is not None:
            self._cache_urls.update({client.root+'/mailFolders/inbox',client.root+'/mailFolders/inbox/childFolders'})
            from urllib.parse import quote
            self._cache_urls.add(client.root+'/messages/'+quote(message_id,safe=''))
        self.metadata_gets=self.byte_gets=0
        self.config,self.root,self.clock=client.config,client.root,client.clock

    def _checked_url(self, *args, **kwargs):
        return self._client._checked_url(*args,**kwargs)

    def _json(self, method, *args, **kwargs):
        if method!='GET':raise GraphError('preview_write_forbidden')
        url=args[0] if args else None
        key=json.dumps([url,kwargs],sort_keys=True)
        if url in self._cache_urls and key in self._metadata:return copy.deepcopy(self._metadata[key])
        self.metadata_gets+=1
        value=self._client._json(method,*args,**kwargs)
        if url in self._cache_urls and len(self._metadata)<3:self._metadata[key]=copy.deepcopy(value)
        return value

    def _response(self, method, *args, **kwargs):
        if method!='GET':raise GraphError('preview_write_forbidden')
        self.byte_gets+=1
        return self._client._response(method,*args,**kwargs)

    def fresh_metadata(self):
        self._metadata.clear()


def read_original(snapshot, directory, config, credential):
    started=time.monotonic()
    message=snapshot['message'];selected=snapshot['selected']
    tempfile.tempdir=directory  # Also controls graph_mail's existing TemporaryFile.
    with operator_client(config,credential) as raw:
        client=ReadOnlyGraph(raw,message_id=message['graph_id'])
        observed=Mailbox(client).message(message['graph_id'])
        allowed={message['current_parent']}
        if message['close_key'] and message['close_payload']:
            intent=json.loads(message['close_payload'])
            # AP05 hashes this insertion order, then persists JSON with sorted keys.
            fields=('destination','destination_id','outcome','source_parent','flag_required','revision')
            if not isinstance(intent,dict) or set(intent)!=set(fields):
                raise GraphError('preview_source_changed')
            intent={name:intent[name] for name in fields}
            if intent.get('revision')!=message['revision'] or digest([message['message_key'],message['revision'],intent])!=message['close_key']:
                raise GraphError('preview_source_changed')
            allowed.add(intent['destination_id'])
        if observed.parent_id not in allowed or observed.received_at.isoformat()!=message['received_at']:
            raise GraphError('preview_source_changed')
        receipt=dict(message,current_parent=observed.parent_id)
        reader=JournalMailbox(client,receipt,snapshot['rows'])
        checksum,size,magic=hashlib.sha256(),0,b''
        path=Path(directory)/'original'
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
        with os.fdopen(fd,'wb') as output,reader.attachment_content(message['graph_id'],selected['graph_id']) as stream:
            while chunk:=stream.read(65536):
                size+=len(chunk)
                if size>MAX_BYTES:raise GraphError('preview_size_limit')
                if not magic:magic=chunk[:5]
                checksum.update(chunk);output.write(chunk)
            output.flush()
        if size!=selected['byte_size'] or checksum.hexdigest()!=selected['raw_sha256']:
            raise GraphError('preview_content_changed')
        # Revalidate selected source and full known manifest after the download as well.
        client.fresh_metadata()
        after=reader.attachments(message['graph_id'])
        if sum(item.id==selected['graph_id'] for item in after)!=1:raise GraphError('preview_source_changed')
        finding=json.loads(selected['effective_finding'] or '{}')
        original=json.loads(selected['original_finding'] or '{}')
        return {'ok':True,'size':size,'sha256':checksum.hexdigest(),
                'diagnostics':dict(metadata_gets=client.metadata_gets,byte_gets=client.byte_gets,elapsed_ms=round((time.monotonic()-started)*1000)),
                'pdf':magic==b'%PDF-' and (finding.get('format') or original.get('format')) in {'PDF','ZUGFeRD/Factur-X'}}


def preview_child(connection, snapshot, directory, config, credential, access_transfer=None):
    from contextlib import ExitStack
    from app.graph import GraphConfig
    from app.notification_certificate import CertificateMaterial
    from app.graph_access_runtime import receive
    admission=ExitStack()
    try:
        try:
            admission.enter_context(receive(access_transfer,GraphConfig.load(config),CertificateMaterial.load(credential)))
        except Exception:
            connection.send_bytes(b'{"ok":false,"code":"graph_access_closed"}')
            return
        try:result=read_original(snapshot,directory,config,credential)
        except GraphError as error:result={'ok':False,'code':error.code}
        except BaseException:result={'ok':False,'code':'preview_unavailable'}
        payload=json.dumps(result,separators=(',',':')).encode()
        if len(payload)>1024:payload=b'{"ok":false,"code":"preview_unavailable"}'
        connection.send_bytes(payload)
    finally:
        try:connection.close()
        finally:admission.close()
