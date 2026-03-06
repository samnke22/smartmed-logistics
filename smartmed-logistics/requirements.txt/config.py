# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/smartmed_db
MONGODB_URI=mongodb://localhost:27017/smartmed

# API Keys
SMARTMED_API_KEY=your_api_key_here
STRIPE_SECRET_KEY=sk_test_your_key_here

# JWT Configuration
JWT_SECRET_KEY=your_jwt_secret_key_here
JWT_ACCESS_TOKEN_EXPIRES=3600

# Environment
FLASK_ENV=production
DEBUG=False
PORT=5000

# External Services
REDIS_URL=redis://localhost:6379
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password