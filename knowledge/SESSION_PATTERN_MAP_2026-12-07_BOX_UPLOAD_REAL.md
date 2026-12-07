# Box Upload Real Callee 2026-12-07

Real Box API 2.0 upload callee. Multipart form-data POST to upload.box.com.
Fail-closed paths: no token rc2, no file rc3, missing file rc4, HTTP/URL error rc4.
Error-tested 4/4 PASS. Size 2058 bytes. SHA-256 16082d7003416636cbf8c32247735cd9457bd913d3a5d187848c91371f8bd.
Wired to bridge B as drop-in callee replacement. No live upload fired - do-no-harm gate holds.
