# Inventory Management System

## Project Overview
A Python Flask REST API application for managing
inventory items, integrated with Jenkins CI automation.

## Technologies
- Python
- Flask
- Pytest
- Git and GitHub
- Jenkins

## Features
- View inventory
- Add inventory items
- Retrieve individual items
- Delete inventory items
- Validate input data
- Automated testing

## Installation

pip install -r requirements.txt

## Run Application

python run.py

## Execute Tests

python -m pytest -v

## API Endpoints

GET /
GET /health
GET /items
GET /items/<id>
POST /items
DELETE /items/<id>