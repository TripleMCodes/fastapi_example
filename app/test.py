from jose import jwt

token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3LCJleHAiOjE3NjMxMjE2NDB9.ehH2mAfcrww56CfxwW0IzSta8fRKxOQuFLB-L_mt_WM"
SECRET_KEY = "mysupersupersecretkey0212202020mysecretkey"
ALGORITHM = "HS256"

payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
print(payload)
