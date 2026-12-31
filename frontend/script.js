const API_URL = "http://127.0.0.1:8000";

async function  searchProducts(query){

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

        const data = await response.json();

        console.log(data);

    }
    catch (error) {
        console.error("API connection error:", error);
    }
    
}