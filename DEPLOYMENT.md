# Deployment Guide - EEC Makeathon 2026

## 🚀 Quick Deploy to Railway

### 1. Push Code to GitHub
```bash
git add .
git commit -m "Prepare for production deployment"
git push origin develop
```

### 2. Deploy on Railway
1. Go to [Railway.app](https://railway.app/)
2. Sign up/Login with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select `extreme-engineering-challenge` repository
5. Railway will auto-detect Django and deploy

### 3. Set Environment Variables in Railway Dashboard
Go to your project → Variables tab, add:
```
SECRET_KEY = (generate random 50 char string)
DEBUG = 0
DJANGO_SETTINGS_MODULE = hackathon_site.settings.production
```

Railway automatically provides `DATABASE_URL` (PostgreSQL)

### 4. Configure Custom Domain
1. In Railway dashboard → Settings → Domains
2. Add domain: `makeathon2026.cgcu.co.uk`
3. Railway will provide CNAME record
4. Go to your DNS provider (Cloudflare/wherever cgcu.co.uk is hosted)
5. Add CNAME record:
   - Name: `makeathon2026`
   - Value: (provided by Railway, e.g., `xyz.railway.app`)
   - Proxy: Off (orange cloud off)
6. Wait 5-30 minutes for DNS propagation
7. Railway will auto-provision SSL certificate

---

## 🎨 Alternative: Deploy to Render

### 1. Push Code to GitHub (same as above)

### 2. Deploy on Render
1. Go to [Render.com](https://render.com/)
2. Sign up/Login with GitHub
3. Click "New +" → "Web Service"
4. Connect `extreme-engineering-challenge` repository
5. Configure:
   - Name: `eec-makeathon-2026`
   - Branch: `develop`
   - Build Command: `./build.sh`
   - Start Command: `gunicorn --bind 0.0.0.0:$PORT --workers 3 --chdir hackathon_site hackathon_site.wsgi:application`

### 3. Add PostgreSQL Database
1. In Render dashboard → "New +" → "PostgreSQL"
2. Name: `eec-makeathon-db`
3. Once created, copy "Internal Database URL"
4. Go back to web service → Environment tab
5. Add `DATABASE_URL` with the copied URL

### 4. Set Environment Variables
Add in Environment tab:
```
SECRET_KEY = (generate random string)
DEBUG = 0
DJANGO_SETTINGS_MODULE = hackathon_site.settings.production
```

### 5. Configure Custom Domain
1. Web service → Settings → Custom Domain
2. Add: `makeathon2026.cgcu.co.uk`
3. Render provides verification instructions
4. Add CNAME record in your DNS:
   - Name: `makeathon2026`
   - Value: (provided by Render)
5. SSL auto-provisioned after verification

---

## 📋 Pre-Deployment Checklist

- [x] Production settings created
- [x] Static files configuration added
- [x] Database configuration (PostgreSQL)
- [x] Security settings enabled (HTTPS, secure cookies)
- [x] Requirements.txt updated with dj-database-url
- [x] Railway/Render config files created
- [ ] Generate SECRET_KEY for production
- [ ] Push code to GitHub
- [ ] Create Railway/Render account
- [ ] Configure environment variables
- [ ] Set up custom domain DNS

---

## 🔑 Generate SECRET_KEY

Run this in Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Or online: https://djecrety.ir/

---

## 📝 DNS Configuration

Contact your CGCU IT administrator to add CNAME record:
```
Type: CNAME
Name: makeathon2026
Value: [provided by Railway/Render]
TTL: 3600 (or Auto)
```

---

## ⚙️ Post-Deployment

After first deployment, run migrations:
1. Railway: Use "Deploy" → terminal or add to build command
2. Render: Automatically runs via build.sh

Create superuser (admin account):
```bash
python hackathon_site/manage.py createsuperuser
```

---

## 💰 Cost Estimate

**Railway Free Tier:**
- $5 credit/month
- Usually enough for small events
- Sleeps after inactivity

**Render Free Tier:**
- 750 hours/month
- Sleeps after 15min inactivity
- Spins up when accessed

Both are FREE for your use case! 🎉

---

## 🆘 Troubleshooting

**Static files not loading?**
- Check STATIC_ROOT in production.py
- Verify collectstatic ran in build logs

**Database errors?**
- Confirm DATABASE_URL is set
- Check migration logs

**Domain not working?**
- Verify CNAME record is correct
- Wait 30 minutes for DNS propagation
- Check SSL certificate status

**500 Error?**
- Check deployment logs
- Verify SECRET_KEY is set
- Confirm DEBUG=0
