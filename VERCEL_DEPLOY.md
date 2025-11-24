# Deploying UNI-CORE Attendance System to Vercel with Supabase

This guide will help you deploy your UNI-CORE Attendance System to Vercel with Supabase database integration.

## Prerequisites

1. A [Vercel](https://vercel.com/) account (free tier is sufficient)
2. A [Supabase](https://supabase.com/) account (free tier is sufficient)
3. Git installed on your computer
4. Vercel CLI (optional, but recommended)

## Step 1: Set up Supabase Database

1. Sign up for a free account at [Supabase](https://supabase.com/)
2. Create a new project
3. Get your database connection string:
   - Go to your project settings
   - Navigate to Database > Connection String
   - Copy the connection string in this format:
     ```
     postgresql://postgres:[YOUR_PASSWORD]@db.[PROJECT_ID].supabase.co:5432/postgres
     ```

## Step 2: Deploy using Vercel Dashboard

1. Login to [Vercel](https://vercel.com/)
2. Click "New Project"
3. Connect your GitHub/GitLab/Bitbucket account
4. Select the repository with your attendance system
5. Configure the project:
   - Framework preset: Other
   - Root directory: backend (if your Flask app is in a subdirectory)
   - Build Command: leave empty
   - Output Directory: leave empty
6. Add environment variables:
   - `SUPABASE_DB_URL`: Your Supabase connection string
   - `VERCEL`: `1`
7. Click "Deploy"

## Step 3: Deploy using Vercel CLI (Alternative)

1. Install the Vercel CLI:
   ```
   npm install -g vercel
   ```

2. Navigate to your project backend directory:
   ```
   cd backend
   ```

3. Login to Vercel:
   ```
   vercel login
   ```

4. Deploy the project:
   ```
   vercel
   ```

5. During the deployment process:
   - Set up and configure your project
   - When prompted for environment variables, add:
     - `SUPABASE_DB_URL`: Your Supabase connection string
     - `VERCEL`: `1`

6. Follow the prompts to complete deployment

## Environment Variables Required

The following environment variables must be set in your Vercel project settings:

| Variable | Description | Example |
|----------|-------------|---------|
| `SUPABASE_DB_URL` | Your Supabase PostgreSQL connection string | `postgresql://postgres:password@db.project-id.supabase.co:5432/postgres` |
| `VERCEL` | Indicates the app is running on Vercel | `1` |

To set environment variables in Vercel:
1. Go to your project in the Vercel dashboard
2. Click on "Settings"
3. Navigate to "Environment Variables"
4. Add the required variables

## Accessing Your Application

Once deployed, your UNI-CORE Attendance System will be accessible at the URL provided by Vercel:
`https://your-project-name.vercel.app`

The following pages will be available:
- Main page: `/`
- Scanner: `/scanner`
- Dashboard: `/dashboard`
- QR Generator: `/qr-generator`
- Improved QR Generator: `/improved-qr-generator`

## Notes on Production Deployment

- The application will automatically create the required database tables on first run
- All attendance data will be stored in your Supabase PostgreSQL database
- The frontend and backend are deployed together as a single Vercel project
- Vercel's free tier is sufficient for most educational use cases

## Troubleshooting

If you encounter any issues:

1. Check build logs in the Vercel dashboard
2. Ensure all dependencies are in `requirements.txt`
3. Verify `vercel.json` configuration is correct
4. Check that environment variables are properly configured
5. Make sure your Supabase database is accessible and the connection string is correct

Common issues:
- Missing environment variables: Make sure `SUPABASE_DB_URL` is set
- Database connection errors: Verify your Supabase connection string
- Build failures: Check that all dependencies are listed in `requirements.txt`