"""Product information follows the existing authenticated AD boundary, on the real configured database."""
import os,tempfile
from pathlib import Path
from unittest.mock import patch
import test_process_api as fixture

class ProductInfoTests(fixture.ProcessApiTests):
    async def test_info_and_fixed_manual_are_authenticated_for_both_roles(self):
        for path in ('/api/product','/api/product/handbook'):
            self.assertEqual((await self.client.get(path)).status_code,401)
        from app import product_info
        with tempfile.TemporaryDirectory() as directory:
            manual=Path(directory)/'manual.pdf';manual.write_bytes(b'%PDF-1.7\nsynthetic\n%%EOF')
            with patch.object(product_info,'MANUAL',manual):
                for role in ('reader','admin'):
                    await self.login(role)
                    response=await self.client.get('/api/product');self.assertEqual(response.status_code,200)
                    self.assertTrue(response.json()['handbook_available'])
                    doc=await self.client.get('/api/product/handbook');self.assertEqual(doc.content,manual.read_bytes())
                    self.assertTrue(doc.headers['content-disposition'].startswith('inline;'));self.assertEqual(doc.headers['cache-control'],'no-store')
                    await self.client.post('/api/auth/logout',headers=self.headers())
    async def test_source_is_current_binding_and_never_document_head(self):
        from app.product_info import product
        for env,expected in (('a'*40,'a'*40),('b'*40,None)):
            with patch.dict(os.environ,{'OPERATIONS_SOURCE_COMMIT':env}),patch('app.product_info.protected_bytes',return_value=('{"source_commit":"'+'a'*40+'"}').encode()):
                value=product();self.assertEqual(value['source_commit'],expected);self.assertIsNone(value['version'])
