# PDD Team 14 Career Guidance Website

## Overview
This is a career guidance website developed for Team 14 PDD. The application provides comprehensive career guidance resources including career assessments, educational pathways, and expert guidance to help individuals discover their ideal career paths.

## Current State
- **Status**: Fully operational Flask web application
- **Framework**: Python Flask with Bootstrap frontend
- **Port**: 5000 (configured for Replit environment)
- **Deployment**: Configured with Gunicorn for production deployment

## Recent Changes (September 15, 2025)
- Set up complete Flask web application structure
- Created responsive frontend with Bootstrap 5
- Implemented multiple pages: Home, About, Career Paths, Contact
- Configured workflow for development server
- Set up deployment configuration with Gunicorn
- Added proper host configuration for Replit proxy environment

## Project Architecture
```
├── app.py                 # Main Flask application
├── templates/             # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Homepage
│   ├── about.html        # About page
│   ├── careers.html      # Career paths page
│   └── contact.html      # Contact form page
├── static/               # Static assets
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # JavaScript functionality
├── .replit               # Replit configuration
├── .gitignore           # Git ignore rules
└── replit.md            # This documentation
```

## Features
- **Homepage**: Welcome section with overview of services
- **About Page**: Information about mission, vision, and offerings
- **Career Paths**: Categorized career options across 6 major industries
- **Contact Form**: Working contact form with AJAX submission
- **Responsive Design**: Mobile-friendly Bootstrap layout

## Technical Configuration
- **Host**: 0.0.0.0 (allows Replit proxy access)
- **Port**: 5000 (standard Replit web port)
- **Debug Mode**: Enabled for development
- **Production**: Gunicorn WSGI server configured for deployment

## Dependencies
- Flask 3.1.2
- Gunicorn 23.0.0
- Bootstrap 5.1.3 (CDN)
- Font Awesome (for icons)

## Development Workflow
1. The Flask development server runs automatically via Replit workflow
2. Changes to templates and static files are immediately visible
3. Python code changes trigger auto-reload in debug mode

## Deployment Ready
- Configured for Replit autoscale deployment
- Uses Gunicorn production server
- Proper host binding for production environment
- Cache control headers can be added if needed