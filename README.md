# Dunguza - Ethiopia's Premier Online Marketplace

**Dunguza** (ዱንጉዛ) is a comprehensive eCommerce platform built specifically for the Ethiopian market using Django. The platform provides a seamless shopping experience with local payment integration through Chapa Payment Gateway, supporting Ethiopian Birr (ETB) and popular local payment methods like Telebirr, CBE Birr, and more.

## Table of Contents
- [Features](#features)
- [Screenshots](#screenshots)
- [Technologies Used](#technologies-used)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [Payment Integration](#payment-integration)
- [Contributing](#contributing)
- [License](#license)

## Features
- **🇪🇹 Ethiopian-Focused**: Built specifically for Ethiopian businesses and customers
- **User Authentication**: Secure user registration, login, password reset, and profile management
- **Product Catalog**: Browse and search products with detailed descriptions and images
- **Shopping Cart**: Add, update, and remove items from the cart seamlessly
- **Checkout Process**: Smooth checkout flow with order summary and address management
- **Chapa Payment Integration**: Integrated with Chapa Payment Gateway for secure Ethiopian payments
- **Multiple Payment Methods**: Support for Telebirr, CBE Birr, Bank Cards, Mobile Money, and more
- **Order Management**: View order history and status updates
- **Ethiopian Birr (ETB)**: Native support for Ethiopian currency
- **Responsive Design**: Mobile-friendly UI ensuring consistent experience across devices
- **Admin Panel**: Manage products, orders, and users efficiently through Django's admin interface
- **Ethiopian Time Zone**: Configured for Africa/Addis_Ababa timezone

## Screenshots

### Home Page
![Homepage Screenshot](Screenshots/Home-Django-Ecommerce-Site.png)

### Wishlist Page
![Wishlist Screenshot](Screenshots/Your-Wishlist.png)

### Order History Page
![Order History Screenshot](Screenshots/Order-History.png)

### Order Details Page
![Order Details Screenshot](Screenshots/Order-Details.png)

### Contact-Us Page
![Contact-Us Screenshot](Screenshots/Contact-Us.png)

### About-Us Page
![About-Us Screenshot](Screenshots/About-Us.png)

### Product Page
![Product Page Screenshot](Screenshots/Product.png)

### Shopping Cart Page
![Cart Page Screenshot](Screenshots/Shopping-Cart.png)

### Login Page
![Login Page Screenshot](Screenshots/Login.png)

### Register Page
![Register Page Screenshot](Screenshots/Register.png)

### Password Reset Page
![Password Reset Screenshot](Screenshots/Password-Reset-Form.png)

### Profile Page
![Profile Screenshot](Screenshots/Profile.png)

### Address Page
![Address Screenshot](Screenshots/Shipping-Address.png)

### Change Password View
![Change Password Screenshot](Screenshots/Change-Password-Page.png)

## Technologies Used
- **Django**: Python-based web framework for backend development
- **HTML/CSS/JavaScript**: Frontend development for responsive and interactive UI
- **Chapa Payment Gateway**: Ethiopian payment gateway for secure local transactions
- **Bootstrap**: Frontend framework for responsive design and UI components
- **SQLite**: Default database for development (easily configurable for production)

## Payment Integration

Dunguza uses **Chapa Payment Gateway**, Ethiopia's leading payment processor, supporting:

### Supported Payment Methods
- 💳 **Telebirr** - Ethiopia's mobile money service
- 🏦 **CBE Birr** - Commercial Bank of Ethiopia digital wallet
- 💰 **Amole** - Dashen Bank's mobile money
- 📱 **HelloCash** - Mobile money service
- 🔄 **E-Birr** - National Bank of Ethiopia digital currency
- 🌍 **International Cards** (Visa, Mastercard, Amex)
- 🏪 **Local Bank Transfers**
- 📲 **Mobile Money** services

### Currency
- **Ethiopian Birr (ETB)** - Native support for local currency

## Setup Instructions
To run this project locally, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/dunguza-ecommerce.git
   cd dunguza-ecommerce
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```
   
3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```env
   SECRET_KEY=your-django-secret-key
   DEBUG=True
   CHAPA_SECRET_KEY=your-chapa-secret-key
   CHAPA_PUBLIC_KEY=your-chapa-public-key
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-email-password
   ```

6. **Apply database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create a superuser (admin):**
   ```bash
   python manage.py createsuperuser
   ```

8. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

9. **Open your web browser and navigate to:**
   ```
   http://127.0.0.1:8000/
   ```

## Usage
- **Admin Panel**: Access the admin panel at `http://127.0.0.1:8000/admin/` to manage products, orders, and users
- **Shopping**: Browse products, add items to cart, and proceed to checkout with Chapa payment gateway
- **Profile Management**: Users can register, login, reset passwords, view order history, and update profiles
- **Ethiopian Experience**: Enjoy a localized shopping experience with Ethiopian Birr pricing and local payment methods

## Chapa Payment Setup

1. **Get Chapa API Keys**:
   - Visit [Chapa Dashboard](https://dashboard.chapa.co/)
   - Sign up for a merchant account
   - Get your Public Key and Secret Key from the API section

2. **Configure Environment Variables**:
   ```env
   CHAPA_SECRET_KEY=CHASECK_TEST-your-secret-key
   CHAPA_PUBLIC_KEY=CHAPUBK_TEST-your-public-key
   ```

3. **Test Payment Methods**:
   - Use Chapa's test cards and mobile numbers for development
   - Refer to [Chapa Documentation](https://developer.chapa.co/docs) for test credentials

## Contributing
Contributions are welcome! Please fork this repository and create a pull request with your proposed features, enhancements, or bug fixes. Help us make Dunguza the best eCommerce platform for Ethiopia!

## License
This project is licensed under the [MIT License](LICENSE).

---

**Dunguza** - ዱንጉዛ - Connecting Ethiopian businesses with customers nationwide! 🇪🇹

