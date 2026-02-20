# Extreme Engineering Challenge 2026

Official website for the Extreme Engineering Challenge 2026 - Snowfield Rescue Edition, hosted by CGCU at Imperial College London: https://makeathon.cgcu.co.uk/

![License](https://img.shields.io/badge/license-GPLv3-blue.svg)

## About

Extreme Engineering Challenge is CGCU's flagship hardware makeathon, bringing together students from across engineering disciplines to design and prototype solutions inspired by extreme-condition scenarios. The 2026 edition challenges participants to develop robust engineering systems suitable for snowfield rescue operations.

**Event Details:**
- 📅 February 21-22, 2026
- 📍 CAGB, 6th Floor, Imperial College London
- 🎯 Theme: Snowfield Rescue Edition

## Tech Stack

This website is built using:

- **Backend**: Django 3.x (Python)
- **Frontend**: React + Materialize CSS
- **Database**: PostgreSQL
- **Caching**: Redis
- **Templating**: Jinja2
- **Styling**: SCSS/SASS

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js & npm/yarn
- Docker & Docker Compose
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/extreme-engineering-challenge.git
   cd extreme-engineering-challenge
   ```

2. **Set up Python environment**
   ```bash
   cd hackathon_site
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   
   Create a `.env` file in `hackathon_site/` with:
   ```bash
   DEBUG=1
   SECRET_KEY=your-secret-key-here
   REACT_APP_DEV_SERVER_URL=http://localhost:8000
   ```

4. **Start the database**
   ```bash
   cd ../development
   docker-compose up -d
   ```

5. **Run migrations**
   ```bash
   cd ../hackathon_site
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

Visit `http://localhost:8000` to see the website.

### Frontend Development

To work on styles:
```bash
cd hackathon_site
yarn install
yarn run scss-watch  # Auto-compile SCSS on save
```

### React Dashboard (Optional)

For the admin dashboard development:
```bash
cd hackathon_site/dashboard/frontend
yarn install
yarn start
```

The React dev server runs on `http://localhost:3000` and proxies requests to Django at `http://localhost:8000`.

## Project Structure

```
hackathon_site/
├── event/              # Landing page and public-facing content
├── registration/       # User registration and applications
├── dashboard/          # React-based admin dashboard
├── hardware/           # Hardware inventory management
├── api/               # API endpoints
└── hackathon_site/    # Main Django settings and configuration
```

## Features

- 📝 Participant registration system
- 📅 Event schedule and timeline
- 🏆 Sponsor showcase
- 📧 Email notifications
- 💬 FAQ section
- 📊 Admin dashboard for event management
- 🔐 User authentication and profiles
- 🛠️ Hardware inventory tracking

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

## License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE.md](LICENSE.md) file for details.

## Acknowledgments

This website is built upon the [IEEE UofT Hackathon Template](https://github.com/ieeeuoft/hackathon-template), customized for the Extreme Engineering Challenge 2026.

## Contact

For questions or support, please reach out to the organizing team.

---

Made with ❤️ for Imperial College London's engineering community
