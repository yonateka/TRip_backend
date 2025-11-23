# MongoDB Setup Instructions

## Problem
The application is trying to connect to MongoDB but it's not running. You're seeing errors like:
```
ServerSelectionTimeoutError: localhost:27017: [WinError 10061] No connection could be made
```

## Solution Options

### Option 1: Install MongoDB Locally (Recommended for Development)

1. **Download MongoDB Community Server:**
   - Visit: https://www.mongodb.com/try/download/community
   - Select Windows x64 version
   - Download and run the installer

2. **Install MongoDB:**
   - Run the installer
   - Choose "Complete" installation
   - Install as a Windows Service (recommended)
   - Install MongoDB Compass (optional GUI tool)

3. **Start MongoDB:**
   - If installed as a service, it should start automatically
   - Or manually start: Open Command Prompt as Administrator and run:
     ```
     net start MongoDB
     ```

4. **Verify MongoDB is running:**
   - Open a new terminal and run:
     ```
     mongosh
     ```
   - If it connects, MongoDB is running correctly

### Option 2: Use MongoDB Atlas (Cloud - Free Tier Available)

1. **Create a free MongoDB Atlas account:**
   - Visit: https://www.mongodb.com/cloud/atlas/register

2. **Create a cluster:**
   - Follow the setup wizard
   - Choose the free M0 tier
   - Select a region close to you

3. **Get your connection string:**
   - Click "Connect" on your cluster
   - Choose "Connect your application"
   - Copy the connection string (looks like: `mongodb+srv://username:password@cluster.mongodb.net/`)

4. **Set up environment variable:**
   - Create a `.env` file in the project root
   - Add your connection string:
     ```
     MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/trip_planner?retryWrites=true&w=majority
     ```
   - Replace `username`, `password`, and `cluster` with your actual values

### Option 3: Use Docker (If you have Docker installed)

1. **Run MongoDB in Docker:**
   ```
   docker run -d -p 27017:27017 --name mongodb mongo:latest
   ```

2. **Verify it's running:**
   ```
   docker ps
   ```

## After Setup

1. **Restart your Django server:**
   - Stop the current server (Ctrl+C)
   - Start it again:
     ```
     python manage.py runserver
     ```

2. **Test the API:**
   - Open your browser and go to: `http://127.0.0.1:8000/api/trips/`
   - You should see an empty array `[]` instead of an error

## Quick Test

To test if MongoDB is accessible, run:
```
python -c "from mongoengine import connect; connect('test'); print('MongoDB connection successful!')"
```

If you see "MongoDB connection successful!", MongoDB is working correctly.

