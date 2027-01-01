StorePro AI | AI-Powered Shopping Assistant

StorePro AI is an AI-powered, web-based shopping assistant designed to improve product discovery through intelligent recommendations and data-driven sales insights.

The system uses machine learning techniques, including TF-IDF vectorization and cosine similarity, to analyze customer search queries and recommend relevant products.

It also includes product information, inventory details, sales analytics, and a responsive user interface.

🚀 Key Features

- 🛍️ Product Catalog:Browse 50 products across 6 categories.
- 🤖 AI-Powered Recommendations:Receive relevant product suggestions based on search queries.
- 🔍 Smart Product Search:Find products using TF-IDF and cosine similarity.
- 📦 Product Information:View product details and inventory availability.
- 📊 Sales Dashboard:Explore sales performance and summary statistics.
- 🏆 Top-Selling Products:Identify popular products through sales analytics.
- 📱 Responsive Design:User-friendly interface developed with Bootstrap 5.
- ⚡ FastAPI Backend:RESTful API for product recommendations and analytics.

🛠️ Technology Stack

| Component | Technologies |
|-----------|--------------|
| Frontend | HTML5, CSS3, JavaScript |
| UI Framework | Bootstrap 5 |
| Icons | Font Awesome |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| ML Techniques | TF-IDF, Cosine Similarity |
| Data Processing | Pandas, NumPy |
| Dataset | CSV Files |

🤖 Machine Learning Approach

StorePro AI uses a content-based recommendation approach to identify products relevant to customer search queries.

Recommendation Process

1. User Query:The customer enters a product search query.
2. Text Vectorization:TF-IDF converts product information and the search query into numerical vectors.
3. Similarity Calculation:Cosine similarity measures the relevance between the query and available products.
4. Product Ranking:Products are ranked according to their similarity scores.
5. Recommendations:The system displays the most relevant products.

Algorithms Used

- TF-IDF Vectorization
- Cosine Similarity
- Content-Based Product Matching

📊 Dataset Overview

The project uses two CSV datasets containing product information and sales records.

| Dataset Information | Value |
|---------------------|-------|
| Total Products | 50 |
| Product Categories | 6 |
| Sales Records | 1,373 |
| Total Units Sold | 4,406 |
| Missing Product IDs in Sales | 0 |

Dataset Usage

Products CSV
- Stores product information.
- Supports product search and recommendations.
- Provides product and inventory details.

Sales CSV
- Stores sales transaction records.
- Supports sales summary calculations.
- Helps identify top-selling products.

⚙️ Installation and Setup

Prerequisites

Make sure the following tools are installed:

- Python
- pip
- Visual Studio Code
- VS Code Live Server Extension

Step 1: Clone the Repository

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd StorePro-AI
```

Step 2: Install Dependencies

Navigate to the backend directory:

```bash
cd backend
```

Install the required Python packages:

```bash
pip install -r ../requirements.txt
```

Step 3: Run the Backend

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The backend will run at:

http://127.0.0.1:8000

Step 4: Access API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

http://127.0.0.1:8000/docs

Step 5: Run the Frontend

1. Open the project in Visual Studio Code.
2. Navigate to the `frontend` directory.
3. Open `index.html`.
4. Right-click and select Open with Live Server.

The shopping assistant interface will open in your browser.

📈 Sales Analytics

StorePro AI includes a sales analytics dashboard that provides insights into product sales.

The dashboard includes:

- Total sales records
- Total units sold
- Sales summary statistics
- Top-selling product analysis
- Product-level sales insights

🎯 Project Objectives

- Develop an intelligent product recommendation system.
- Improve product discovery using machine learning.
- Implement TF-IDF and cosine similarity for product matching.
- Integrate FastAPI with a responsive frontend.
- Analyze product sales using Python data-processing libraries.
- Demonstrate the practical application of AI in e-commerce.

 ✅ Project Status

Status: Developed and Tested Locally

The following components have been implemented and tested:

-  FastAPI backend
  Product catalog
-  TF-IDF recommendation engine
-  Cosine similarity matching
  Product search functionality
  Sales analytics
      Top-selling product analysis
-  Responsive Bootstrap 5 frontend
  Local testing

🔮 Future Improvements

Potential enhancements include:

- User authentication and personalized profiles
- Recommendation history
- Collaborative filtering
- Customer ratings and reviews
- Shopping cart functionality
- Online payment integration
- Cloud deployment

📌 Conclusion

StorePro AI demonstrates how machine learning can enhance traditional e-commerce applications through intelligent product recommendations.

By combining TF-IDF, cosine similarity, FastAPI, and modern frontend technologies, the project provides a practical solution for product discovery and sales analysis.
