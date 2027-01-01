
// ==========================================
// STOREPRO AI - MAIN JAVASCRIPT
// ==========================================

const API_URL = "http://127.0.0.1:8000";

// ==========================================
// 1. HTML ELEMENTS
// ==========================================

const chatForm = document.getElementById("chatForm");
const chatInput = document.getElementById("chatInput");
const chatMessages = document.getElementById("chatMessages");
const sendButton = document.getElementById("sendButton");

// Product filter elements
const productSearch = document.getElementById("productSearch");
const categoryFilter = document.getElementById("category");
const priceFilter = document.getElementById("pricefilter");
const stockFilter = document.getElementById("stockfilter");
const sortProducts = document.getElementById("sortProducts");
const productContainer = document.getElementById("productContainer");
const productResultCount = document.getElementById("productResultCount");

// Store all products here
let allProducts = [];

// ==========================================
// 2. CHATBOT MESSAGE FUNCTION
// ==========================================

function addMessage(message, sender) {

    if (!chatMessages) return;

    const messageWrapper = document.createElement("div");

    messageWrapper.className =
        sender === "user"
            ? "d-flex justify-content-end mb-3"
            : "d-flex align-items-start gap-2 mb-3";

    const messageBox = document.createElement("div");

    messageBox.className =
        sender === "user"
            ? "bg-primary text-white rounded p-3"
            : "bg-light border rounded p-3";

    const paragraph = document.createElement("p");

    paragraph.className = "mb-0";
    paragraph.textContent = message;

    messageBox.appendChild(paragraph);

    if (sender === "bot") {

        const avatar = document.createElement("img");

        avatar.src = "images/ai.PNG";
        avatar.width = 35;
        avatar.height = 35;
        avatar.className = "rounded-circle";
        avatar.alt = "AI Assistant";

        messageWrapper.appendChild(avatar);
    }

    messageWrapper.appendChild(messageBox);
    chatMessages.appendChild(messageWrapper);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// ==========================================
// 3. DISPLAY PRODUCT RECOMMENDATIONS
// ==========================================

function displayProducts(recommendations) {

    if (!recommendations || recommendations.length === 0) {

        addMessage("Sorry, no matching products were found.", "bot");
        return;
    }

    addMessage(
        `I found ${recommendations.length} recommended products for you:`,
        "bot"
    );

    recommendations.forEach(product => {

        const messageWrapper = document.createElement("div");

        messageWrapper.className =
            "d-flex align-items-start gap-2 mb-3";

        const productBox = document.createElement("div");

        productBox.className = "bg-light border rounded p-3";

        const name = document.createElement("h6");

        name.className = "mb-2 fw-bold";
        name.textContent = product.name || "Unnamed Product";

        const category = document.createElement("p");

        category.className = "mb-1";
        category.textContent =
            `Category: ${product.category || "N/A"}`;

        const price = document.createElement("p");

        price.className = "mb-0 fw-bold text-primary";
        price.textContent =
            `Price: ৳${product.price ?? "N/A"}`;

        productBox.append(name, category, price);

        messageWrapper.appendChild(productBox);

        chatMessages.appendChild(messageWrapper);

    });

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// ==========================================
// 4. SEARCH PRODUCTS USING FASTAPI
// ==========================================

async function searchProducts(query) {

    if (!sendButton) return;

    sendButton.disabled = true;
    sendButton.textContent = "Searching...";

    try {

        const response = await fetch(`${API_URL}/recommend`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                query: query,
                limit: 5
            })

        });

        if (!response.ok) {

            let errorMessage = `API Error: ${response.status}`;

            try {

                const errorData = await response.json();

                errorMessage = errorData.detail || errorMessage;

            } catch {
                // Keep default error message.
            }

            throw new Error(errorMessage);
        }

        const data = await response.json();

        console.log("Recommendation API:", data);

        displayProducts(data.recommendations);

    }

    catch (error) {

        console.error("Chatbot error:", error);

        addMessage(
            "Sorry! I couldn't connect to the recommendation service. Please try again.",
            "bot"
        );

    }

    finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send";

    }
}

// ==========================================
// 5. CHAT FORM SUBMISSION
// ==========================================

function initializeChatbot() {

    if (!chatForm || !chatInput || !chatMessages || !sendButton) {

        console.error("Chatbot HTML elements are missing.");
        return;
    }

    chatForm.addEventListener("submit", function(event) {

        event.preventDefault();

        const query = chatInput.value.trim();

        if (!query) return;

        addMessage(query, "user");

        chatInput.value = "";

        searchProducts(query);

    });
}

// ==========================================
// 6. LOAD DASHBOARD STATISTICS
// ==========================================

async function loadDashboardStats() {

    try {

        const response = await fetch(`${API_URL}/sales/summary`);

        if (!response.ok) {

            throw new Error(
                `Statistics API error: ${response.status}`
            );
        }

        const data = await response.json();

        console.log("Dashboard Statistics:", data);

        const totalProducts = document.getElementById("totalProducts");
        const totalSales = document.getElementById("totalSales");
        const salesRecords = document.getElementById("salesRecords");
        const salesDateRange = document.getElementById("salesDateRange");

        if (totalProducts) {
            totalProducts.textContent = data.total_products ?? 0;
        }

        if (totalSales) {
            totalSales.textContent = data.total_units_sold ?? 0;
        }

        if (salesRecords) {
            salesRecords.textContent = data.total_sales_records ?? 0;
        }

        if (salesDateRange) {

            salesDateRange.textContent =
                `${data.start_date || "N/A"} - ${data.end_date || "N/A"}`;
        }

    }

    catch (error) {

        console.error("Dashboard statistics error:", error);

    }
}

// ==========================================
// 7. LOAD PRODUCTS FROM FASTAPI
// ==========================================

async function loadProducts() {

    if (!productContainer) {

        console.error("Product container not found in HTML.");
        return;
    }

    try {

        productContainer.innerHTML = `
            <div class="col-12 text-center py-4">
                <div class="spinner-border text-primary"></div>
                <p class="text-muted mt-2">Loading products...</p>
            </div>
        `;

        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {

            throw new Error(
                `Products API error: ${response.status}`
            );
        }

        const products = await response.json();

        allProducts = products;

        console.log("Loaded Products:", allProducts);

        applyProductFilters();

    }

    catch (error) {

        console.error("Product loading error:", error);

        productContainer.innerHTML = `
            <div class="col-12">
                <div class="alert alert-danger">
                    Unable to load products.
                    Please check your backend connection.
                </div>
            </div>
        `;
    }
}

// ==========================================
// 8. FILTER AND SORT PRODUCTS
// ==========================================

function applyProductFilters() {

    if (!productContainer) return;

    const searchValue = productSearch
        ? productSearch.value.trim().toLowerCase()
        : "";

    const selectedCategory = categoryFilter
        ? categoryFilter.value.toLowerCase()
        : "all";

    const selectedPrice = priceFilter
        ? priceFilter.value
        : "all";

    const selectedStock = stockFilter
        ? stockFilter.value
        : "all";

    const selectedSort = sortProducts
        ? sortProducts.value
        : "relevance";

    let filteredProducts = allProducts.filter(product => {

        const name = String(product.name || "").toLowerCase();

        const category = String(product.category || "").toLowerCase();

        const description = String(
            product.description || ""
        ).toLowerCase();

        const tags = String(product.tags || "").toLowerCase();

        const color = String(product.color || "").toLowerCase();

        const price = Number(product.price) || 0;

        const stock = Number(product.stock_qty) || 0;

        // Search filter
        const matchesSearch =
            name.includes(searchValue) ||
            category.includes(searchValue) ||
            description.includes(searchValue) ||
            tags.includes(searchValue) ||
            color.includes(searchValue);

        // Category filter
        const matchesCategory =
            selectedCategory === "all" ||
            category === selectedCategory;

        // Price filter
        let matchesPrice = true;

        if (selectedPrice === "low") {
            matchesPrice = price < 1000;
        }

        else if (selectedPrice === "medium") {
            matchesPrice = price >= 1000 && price <= 5000;
        }

        else if (selectedPrice === "high") {
            matchesPrice = price > 5000;
        }

        // Stock filter
        let matchesStock = true;

        if (selectedStock === "available") {
            matchesStock = stock > 0;
        }

        else if (selectedStock === "out-of-stock") {
            matchesStock = stock <= 0;
        }

        return (
            matchesSearch &&
            matchesCategory &&
            matchesPrice &&
            matchesStock
        );

    });

    // Sorting
    if (selectedSort === "low-high") {

        filteredProducts.sort(
            (a, b) => Number(a.price) - Number(b.price)
        );

    }

    else if (selectedSort === "high-low") {

        filteredProducts.sort(
            (a, b) => Number(b.price) - Number(a.price)
        );

    }

    else if (selectedSort === "name") {

        filteredProducts.sort(
            (a, b) => String(a.name || "").localeCompare(
                String(b.name || "")
            )
        );

    }

    // Update result count
    if (productResultCount) {

        productResultCount.textContent =
            `Showing ${filteredProducts.length} of ${allProducts.length} products`;

    }

    // Display filtered products
    renderProducts(filteredProducts);

}

// ==========================================
// 9. DISPLAY PRODUCT CARDS
// ==========================================

function renderProducts(products) {

    if (!productContainer) return;

    productContainer.innerHTML = "";

    if (!products.length) {

        productContainer.innerHTML = `
            <div class="col-12 text-center py-4">
                <i class="fa-solid fa-box-open fa-3x text-secondary mb-3"></i>
                <h5>No products found</h5>
                <p class="text-muted">
                    Try changing your search or filters.
                </p>
            </div>
        `;

        return;
    }

    products.forEach(product => {

        const stock = Number(product.stock_qty) || 0;

        const inStock = stock > 0;

        const productColumn = document.createElement("div");

        productColumn.className = "col";

        const card = document.createElement("div");

        card.className = "card border-0 shadow-sm h-100";

        // Product image placeholder
        const imageArea = document.createElement("div");

        imageArea.className =
            "bg-light d-flex align-items-center justify-content-center";

        imageArea.style.height = "180px";

        const imageIcon = document.createElement("i");

        imageIcon.className =
            "fa-solid fa-box-open fa-3x text-secondary";

        imageArea.appendChild(imageIcon);

        // Card body
        const body = document.createElement("div");

        body.className = "card-body";

        // Stock badge
        const badge = document.createElement("span");

        badge.className = inStock
            ? "badge bg-success mb-2"
            : "badge bg-danger mb-2";

        badge.textContent = inStock
            ? "In Stock"
            : "Out of Stock";

        // Product name
        const name = document.createElement("h6");

        name.className = "fw-bold";

        name.textContent =
            product.name || "Unnamed Product";

        // Product description
        const description = document.createElement("p");

        description.className = "text-secondary small";

        description.textContent =
            product.description || "No description available.";

        // Product category
        const category = document.createElement("p");

        category.className = "text-muted small";

        category.textContent =
            `Category: ${product.category || "N/A"}`;

        // Product price
        const price = document.createElement("h5");

        price.className = "text-primary fw-bold";

        price.textContent =
            `৳${product.price ?? "N/A"}`;

        // Product stock
        const stockText = document.createElement("p");

        stockText.className = "small text-secondary";

        stockText.textContent =
            `Available stock: ${stock}`;

        // Product button
        const button = document.createElement("button");

        button.type = "button";

        button.className = inStock
            ? "btn btn-primary btn-sm w-100 mt-2"
            : "btn btn-secondary btn-sm w-100 mt-2";

        button.textContent = inStock
            ? "View Product"
            : "Out of Stock";

        button.disabled = !inStock;

        // Append elements
        body.append(
            badge,
            name,
            description,
            category,
            price,
            stockText,
            button
        );

        card.append(imageArea, body);

        productColumn.appendChild(card);

        productContainer.appendChild(productColumn);

    });

}

// ==========================================
// 10. CONNECT FILTER EVENTS
// ==========================================

function initializeProductFilters() {

    if (productSearch) {

        productSearch.addEventListener(
            "input",
            applyProductFilters
        );

    }

    if (categoryFilter) {

        categoryFilter.addEventListener(
            "change",
            applyProductFilters
        );

    }

    if (priceFilter) {

        priceFilter.addEventListener(
            "change",
            applyProductFilters
        );

    }

    if (stockFilter) {

        stockFilter.addEventListener(
            "change",
            applyProductFilters
        );

    }

    if (sortProducts) {

        sortProducts.addEventListener(
            "change",
            applyProductFilters
        );

    }

    const filterSearchButton =
        document.getElementById("filterSearchButton");

    if (filterSearchButton) {

        filterSearchButton.addEventListener(
            "click",
            applyProductFilters
        );

    }

}

// ==========================================
// 11. INITIALIZE DASHBOARD
// ==========================================

document.addEventListener("DOMContentLoaded", function() {

    console.log("StorePro AI initialized.");

    initializeChatbot();

    initializeProductFilters();

    loadProducts();

    loadDashboardStats();

});
