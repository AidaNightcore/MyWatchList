<h3 align="center">MyWatchList</h3>

<div align="center">

[![Status](https://img.shields.io/badge/status-active-success.svg)]()
[![GitHub Issues](https://img.shields.io/github/issues/AidaNightcore/MyWatchList.svg)](https://github.com/AidaNightcore/MyWatchList/issues)
[![GitHub Pull Requests](https://img.shields.io/github/issues-pr/AidaNightcore/MyWatchList.svg)](https://github.com/AidaNightcore/MyWatchList/pulls)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](/LICENSE)

</div>

---

<p align="center"> A full-stack community platform for managing your personal entertainment watchlist. Track movies, TV shows, and books, dive into your stats, connect with friends, and engage with our community forum.
    <br> 
</p>

## 📝 Table of Contents

- [About](#about)
- [Getting Started](#getting_started)
- [Deployment](#deployment)
- [Usage](#usage)
- [Built Using](#built_using)
- [TODO](TODO.md)
- [Authors](#authors)
- [Acknowledgments](#acknowledgement)

## 🧐 About <a name = "about"></a>

A web application for organizing and tracking personal media collections, including movies, TV shows, and books. It offers tools for viewing personal statistics, connecting with friends to compare collections, and a community forum for discussion. The application enriches media entries by pulling metadata from external services like Tastedive and OMDB. The project is built with a React frontend and a Flask backend.

## 🏁 Getting Started <a name = "getting_started"></a>

These instructions will get you a copy of the full project up and running on your local machine for development and testing purposes. This project requires setting up both the backend and the frontend.

### Prerequisites

You need to have the following software installed:

- A recent version of [Node.js](https://nodejs.org/en/) and npm.
- A recent version of [Python 3](https://www.python.org/downloads/) and pip.
- A running instance of [PostgreSQL](https://www.postgresql.org/download/).
- A running instance of [Redis](https://redis.io/download) for caching and session management.
- API keys for [Tastedive](https://www.themoviedb.org/documentation/api) and [OMDB](http://www.omdbapi.com/).

```bash
# Check Node.js and npm
node -v
npm -v

# Check Python
python --version

# Check PostgreSQL
psql --version

# Check Redis
redis-cli ping
```

### Installing

A step-by-step series of examples to get a development environment running.

First, clone the repository to your local machine.

```bash
git clone https://github.com/AidaNightcore/MyWatchList.git
cd MyWatchList
```

#### Backend Setup

Navigate to the backend directory (assumed to be `backend`).

```bash
cd backend
```

Create and activate a Python virtual environment.

```bash
# For macOS/Linux
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.\venv\Scripts\activate
```

Install the required Python packages from `requirements.txt`.

```bash
pip install -r requirements.txt
```

Create a `.env` file in the `backend` directory for your environment variables. Use the following as a template, filling in your specific credentials and API keys.

```
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/MyWatchList
SECRET_KEY= INSERTASECRETKEY
JWT_SECRET_KEY=INSERTASECRETKEY
REDIS_URL=redis://localhost:6379/0
SQLALCHEMY_DATABASE_URI=postgresql+psycopg2://postgres:postgres@localhost:5432/MyWatchList
TASTEDIVE_API_KEY= YOUR-KEY
OMDB= YOUR-KEY
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 465
MAIL_USERNAME = 'your_username'
MAIL_PASSWORD = 'your_password'
MAIL_DEFAULT_SENDER = 'your_email@example.com'
```

Run the database migrations to set up your database schema.

```bash
flask db upgrade
```

Finally, start the Flask development server.

```bash
flask run
```

The backend API should now be running at `http://127.0.0.1:5000`.

#### Frontend Setup

Open a new terminal. Navigate to the frontend directory (assumed to be `frontend`).

```bash
cd frontend
```

Install the required npm packages.

```bash
npm install
```

Start the Vite development server.

```bash
npm run dev
```

The frontend application should now be running at `http://localhost:5173` (or another port specified by Vite).

## 🔧 Running the tests <a name = "tests"></a>

This project currently does not have a dedicated test suite. Testing was done manually during development to ensure all features function as expected.

## 🎈 Usage <a name="usage"></a>

Once both the backend and frontend are running, you can use the application:

1.  **Register/Login:** Create a new account or log in to an existing one to manage your personal lists and access community features. You may need to verify your email during registration.
2.  **Manage Your Library:** Add, update, or remove movies, TV shows, and books from your personal collection. When adding a new title, the app will automatically fetch rich metadata, posters, and ratings from Tastedive and OMDB (needs modification in backend routes) or a CSV file.
3.  **View Your Stats:** Navigate to your profile's 'Stats' section to see detailed visualizations of your media consumption, powered by charts and graphs.
4.  **Connect with Friends:** Use the search feature to find other users and send friend requests. Once accepted, they'll appear in your friends list.
5.  **Compare Stats:** Visit a friend's profile to compare your media statistics side-by-side and see how your tastes align.
6.  **Join the Forum:** Access the community forum to create new discussion threads, reply to posts about your favorite media, and connect with the broader community.
7.  **Email Notifications:** Receive email notifications for important events, such as new friend requests, replies to your forum posts, or password reset requests.

## 🚀 Deployment <a name = "deployment"></a>

To deploy this full-stack application on a live system, you will need a robust setup. A common and secure approach is to use Nginx as a reverse proxy.

### General Production Steps

1.  A production-ready PostgreSQL database.
2.  A production-ready Redis instance.
3.  A server (e.g., running Ubuntu) to host the application.
4.  Configure production environment variables for both the backend and the frontend.
5.  For the backend, use a production WSGI server like **Gunicorn**.
6.  For the frontend, build the static files using `npm run build`.

### Detailed Nginx Reverse Proxy Setup

Nginx will act as a single entry point for your application, handling SSL termination, serving static files, and forwarding API requests to your Flask backend.

1.  **Install Nginx and Gunicorn:**

    ```bash
    sudo apt update
    sudo apt install nginx python3-pip python3-dev build-essential libssl-dev libffi-dev
    pip install gunicorn
    ```

2.  **Build the Frontend:**

    ```bash
    cd frontend
    npm run build
    ```

    This creates a `dist` folder containing your static React app.

3.  **Configure Nginx:**
    Create a new configuration file at `/etc/nginx/sites-available/mywatchlist`:

    ```nginx
    server {
        listen 80;
        server_name your_domain.com www.your_domain.com;

        # Path to your built React app
        root /path/to/your/project/frontend/dist;
        index index.html index.htm;

        # Serve static files directly
        location / {
            try_files $uri $uri/ /index.html;
        }

        # Proxy API requests to Flask/Gunicorn backend
        location /api {
            proxy_pass http://127.0.0.1:5000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
    ```

4.  **Enable Site and Restart Nginx:**
    ```bash
    sudo ln -s /etc/nginx/sites-available/mywatchlist /etc/nginx/sites-enabled/
    sudo nginx -t
    sudo systemctl restart nginx
    ```

### Security Hardening with ModSecurity and OWASP Rules

To protect your application from common web vulnerabilities, you can integrate ModSecurity, a Web Application Firewall (WAF), with Nginx.

1.  **Install ModSecurity for Nginx:**

    ```bash
    sudo apt install libnginx-mod-http-modsecurity
    ```

2.  **Enable ModSecurity in your Nginx config:**
    Add the following lines inside the `http` block in `/etc/nginx/nginx.conf`:

    ```nginx
    modsecurity on;
    modsecurity_rules_file /etc/nginx/modsec/main.conf;
    ```

3.  **Install OWASP Core Rule Set (CRS):**
    The CRS provides a set of generic attack detection rules. Download and configure it:

    ```bash
    sudo apt install modsecurity-crs
    # Then, include the CRS config in your /etc/nginx/modsec/main.conf
    Include /usr/share/modsecurity-crs/*.conf
    ```

4.  **Restart Nginx:**
    ```bash
    sudo systemctl restart nginx
    ```

### OWASP Security Best Practices Checklist

When deploying, always consider the [OWASP Top 10](https://owasp.org/www-project-top-ten/):

- **A01:2021 - Broken Access Control:** Ensure your JWT tokens are validated on every protected route and that users can only access their own data.
- **A02:2021 - Cryptographic Failures:** Use a strong, randomly generated `JWT_SECRET_KEY`. Store all secrets in environment variables, not in code. Enforce HTTPS.
- **A03:2021 - Injection:** Use SQLAlchemy's ORM features (parameterized queries) to prevent SQL Injection. Never format queries directly with user input.
- **A05:2021 - Security Misconfiguration:** Disable Flask's debug mode (`FLASK_ENV=production`). Keep Nginx, Python, and all dependencies updated.
- **A07:2021 - Identification and Authentication Failures:** Implement secure password storage (e.g., hashing with bcrypt) and secure session management via JWTs with short expiration times.

## ⛏️ Built Using <a name = "built_using"></a>

### Frontend

- [React](https://reactjs.org/) - UI Library
- [Vite](https://vitejs.dev/) - Build Tool & Dev Server
- [MUI (Material-UI)](https://mui.com/) - UI Component Library
- [PrimeReact](https://primereact.org/) - A rich set of open-source UI components
- [React Router](https://reactrouter.com/) - Client-side Routing
- [Axios](https://axios-http.com/) - HTTP Client for API requests
- [FilePond](https://pqina.nl/filepond/) - A flexible and accessible JavaScript file upload library
- [Zustand](https://github.com/pmndrs/zustand) - State Management
- [Recharts](https://recharts.org/) - Chart library for Stats visualization

### Backend

- [Python](https://www.python.org/) - Programming Language
- [Flask](https://flask.palletsprojects.com/) - Web Framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - SQL Toolkit and ORM
- [Flask-SQLAlchemy](https://flask-sqlalchemy.palletsprojects.com/) - Flask extension that adds SQLAlchemy support
- [Flask-Migrate](https://flask-migrate.readthedocs.io/) - Database migration tool
- [Flask-CORS](https://flask-cors.readthedocs.io/) - Extension to handle Cross-Origin Resource Sharing (CORS)
- [Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/) - JWT authentication extension
- [Flask-Mail](https://pythonhosted.org/Flask-Mail/) - Extension for sending email messages
- [Werkzeug](https://werkzeug.palletsprojects.com/) - WSGI utility library for Python
- [PyJWT](https://pyjwt.readthedocs.io/en/stable/) - For JSON Web Token (JWT) encoding and decoding
- [PostgreSQL](https://www.postgresql.org/) - Database
- [psycopg2-binary](https://pypi.org/project/psycopg2-binary/) - PostgreSQL adapter for Python
- [Redis](https://redis.io/) - In-memory data structure store, used for caching session management
- [Tastedive API](https://www.themoviedb.org/documentation/api) - For fetching movie, TV show and Books recommendations
- [OMDB API](http://www.omdbapi.com/) - For fetching movie information

## ✍️ Authors <a name = "authors"></a>

- [@AidaNightcore](https://github.com/AidaNightcore) - Initial work

## 🎉 Acknowledgements <a name = "acknowledgement"></a>

- Hat tip to anyone whose code was used
