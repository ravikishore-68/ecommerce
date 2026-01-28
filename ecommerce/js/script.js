function addToCart(name, price, image) {

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    cart.push({
        name: name,
        price: price,
        image: image
    });

    localStorage.setItem("cart", JSON.stringify(cart));

    alert("Item added to cart!");
}



function showCart() {

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    let cartItemsDiv = document.getElementById("cartItems");

    cartItemsDiv.innerHTML = "";

    cart.forEach(function(item) {
        cartItemsDiv.innerHTML += `
            <div class="cart-card">
                <img src="${item.image}" width="150">
                <h3>${item.name}</h3>
                <p>Price: ₹${item.price}</p>
            </div>
            <hr>
        `;
    });
}
