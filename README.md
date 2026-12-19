# products-list
Product Management API

A RESTful API built with Python and FastAPI to manage products through standard CRUD operations. This project demonstrates API development, request handling, data validation, and HTTP communication using FastAPI and Pydantic.

Features

- Create Products: Add new products using POST requests.
- Retrieve Products: Get all products or retrieve a specific product by its ID.
- Filter Products: Filter products based on their maximum price using query parameters.
- Update Products: Update existing product information using PUT requests.
- Delete Products: Remove products by their unique ID.
- Data Validation: Validate incoming request data using Pydantic models.
- Error Handling: Handle invalid requests and missing products using HTTP status codes and HTTPException.

Tech Stack

- Python
- FastAPI
- Pydantic
- Uvicorn
- REST API
- HTTP Methods (GET, POST, PUT, DELETE)

API Endpoints

Method| Endpoint| Description
GET| "/products"| Retrieve all products
POST| "/products"| Create a new product
GET| "/products/{id}"| Retrieve a product by ID
PUT| "/products/{id}"| Update an existing product
DELETE| "/products/{id}"| Delete a product

Query Parameters

The API supports optional price filtering.

Example:

GET /products?max_price=100

Returns products with a price less than or equal to 100.

Installation & Setup

1. Clone the repository:

git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

cd products-list

3. Install dependencies:

pip install fastapi uvicorn

4. Start the development server:

uvicorn main:app --reload

5. Open the interactive API documentation:

http://127.0.0.1:8000/docs

API Documentation

Interactive API documentation is automatically generated using Swagger UI, allowing developers to test all available endpoints directly from their browser.

Project Architecture

The application currently uses an in-memory Python list to store product data. This makes it suitable for demonstrating CRUD operations and understanding RESTful API fundamentals.

Note: Data is not persisted between server restarts. Database integration can be added in future versions.

Learning Objectives

This project was developed to practice:

- RESTful API design principles
- FastAPI application development
- Python functions and data structures
- Pydantic data validation
- HTTP request and response handling
- Path and query parameters
- Error handling and HTTP status codes

License

This project is open-source and available for educational purposes.

