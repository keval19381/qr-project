# Deploying the QR Attendance System to Render.com

This guide will help you deploy your QR Attendance System to Render.com for free.

## Steps to Deploy

1. **Sign up for Render.com**
   - Go to [render.com](https://render.com/) and sign up for a free account
   - Verify your email address

2. **Connect your Git repository**
   - In the Render dashboard, click on "New+"
   - Select "Web Service"
   - Connect your GitHub/GitLab account
   - Select your QR Attendance System repository

3. **Configure your Web Service**
   - **Name**: `qr-attendance-system` (or any name you prefer)
   - **Runtime**: `Python 3`
   - **Build Command**: `cd backend && chmod +x build.sh && ./build.sh`
   - **Start Command**: `cd backend && gunicorn app:app`
   - **Plan**: Select the Free plan

4. **Set Environment Variables**
   - Add the following environment variables:
     - `RENDER`: `true`
     - `PYTHON_VERSION`: `3.9.0`

5. **Deploy!**
   - Click "Create Web Service"
   - Wait for the deployment to complete

After successful deployment, your QR Attendance System will be accessible at the URL provided by Render.

## Accessing Your Application

Once deployed, you can access your application at:
`https://your-service-name.onrender.com`

The following pages will be available:
- Main page: `/`
- Scanner: `/scanner`
- Dashboard: `/dashboard`
- QR Generator: `/qr-generator`
- Improved QR Generator: `/improved-qr-generator`

## Notes on Free Tier Limitations

- The free tier of Render.com will spin down your service after 15 minutes of inactivity
- When a new request comes in, it will spin up again (taking about 30 seconds for the first request)
- The database is stored in an ephemeral file system, meaning data will be reset if the service restarts
- For production use, consider upgrading to a paid plan and using a proper database service

## Troubleshooting

If you encounter any issues, check the Render.com logs for your service in the Render dashboard. 