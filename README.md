# Playwright API Testing Project

This is a comprehensive API testing project built with Playwright and pytest for testing a grocery store API.

## Project Structure

- **authentications/**: Authentication tests (API Key and Basic Auth)
- **products/**: Product-related API tests
- **cart/**: Shopping cart operations tests
- **orders/**: Order creation and management tests
- **status/**: API status checks
- **python_files/**: Utility scripts for data handling
- **conftest.py**: pytest configuration and fixtures
- **global_data.json**: Global configuration and state management

## Setup

1. Install dependencies: `pip install pytest-playwright`
2. Configure the base URL in `global_data.json`
3. Update authentication tokens as needed

## Running Tests

Use the provided batch files:
- `run_tests.bat`: Run tests with pytest
- `Runme.bat`: Quick run command for specific test modules

Or run pytest directly:
```bash
pytest products cart orders -s
```

## Test Dependencies

Tests use pytest markers for dependency management:
- `create_cart`: Initial cart creation
- `add_item_to_cart`: Adding items to created cart
- `delete_item`: Deleting items from cart

## Configuration

Edit `global_data.json` to configure:
- `base_url`: API endpoint
- `accessToken`: Bearer token for authenticated requests
- `cart_id`: Cart identifier (auto-populated during tests)

## API Endpoints

- `/products`: Get product listings
- `/products/{id}`: Get specific product
- `/carts`: Create cart
- `/carts/{id}/items`: Add/remove items from cart
- `/orders`: Create orders
- `/status`: Check API health
