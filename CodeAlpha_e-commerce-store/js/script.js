const cartStorageKey = 'ecommerce-cart';
const wishlistStorageKey = 'ecommerce-wishlist';
const userStorageKey = 'ecommerce-user';

function getStoredList(key) {
	try {
		return JSON.parse(localStorage.getItem(key)) || [];
	} catch (error) {
		return [];
	}
}

function getWishlist() {
	return getStoredList(wishlistStorageKey);
}

function getCart() {
	try {
		return JSON.parse(localStorage.getItem(cartStorageKey)) || [];
	} catch (error) {
		return [];
	}
}

function saveCart(cart) {
	localStorage.setItem(cartStorageKey, JSON.stringify(cart));
	updateCartCount(cart);
}

function updateCartCount(cart = getCart()) {
	const itemCount = cart.reduce((total, item) => total + item.quantity, 0);
	const cartLinks = document.querySelectorAll('a[href="cart.html"]');

	cartLinks.forEach((link) => {
		link.textContent = itemCount > 0 ? `Cart (${itemCount})` : 'Cart';
	});
}

function showMessage(message) {
	const messageBox = document.createElement('div');
	messageBox.textContent = message;
	messageBox.setAttribute('role', 'status');
	messageBox.style.cssText = `
		position: fixed;
		right: 24px;
		bottom: 24px;
		z-index: 2000;
		padding: 12px 18px;
		border-radius: 6px;
		background: #111827;
		color: #ffffff;
		font: 500 14px Poppins, sans-serif;
		box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
	`;

	document.body.appendChild(messageBox);

	window.setTimeout(() => {
		messageBox.remove();
	}, 2500);
}

function setupProductFeatures() {
	const productCards = document.querySelectorAll('.product-card');
	const searchInput = document.querySelector('#product-search');

	productCards.forEach((card) => {
		const productName = card.querySelector('h3')?.textContent.trim();
		const productButton = card.querySelector('.product-btn');

		if (!productName || card.querySelector('.wishlist-btn')) {
			return;
		}

		const wishlistButton = document.createElement('button');
		wishlistButton.type = 'button';
		wishlistButton.className = 'wishlist-btn';
		wishlistButton.dataset.name = productName;
		wishlistButton.setAttribute('aria-label', `Add ${productName} to wishlist`);
		wishlistButton.textContent = getWishlist().includes(productName) ? '♥' : '♡';
		productButton?.parentElement.prepend(wishlistButton);
	});

	searchInput?.addEventListener('input', (event) => {
		const query = event.target.value.toLowerCase().trim();
		productCards.forEach((card) => {
			const productName = card.querySelector('h3')?.textContent.toLowerCase() || '';
			card.hidden = !productName.includes(query);
		});
	});
}

function toggleWishlist(button) {
	const wishlist = getWishlist();
	const productName = button.dataset.name;
	const productIndex = wishlist.indexOf(productName);

	if (productIndex >= 0) {
		wishlist.splice(productIndex, 1);
		button.textContent = '♡';
		button.setAttribute('aria-label', `Add ${productName} to wishlist`);
		showMessage(`${productName} removed from wishlist.`);
	} else {
		wishlist.push(productName);
		button.textContent = '♥';
		button.setAttribute('aria-label', `Remove ${productName} from wishlist`);
		showMessage(`${productName} saved to your wishlist.`);
	}

	localStorage.setItem(wishlistStorageKey, JSON.stringify(wishlist));
}

function setupAuthForms() {
	const authForm = document.querySelector('.auth-form');

	if (!authForm) {
		return;
	}

	authForm.addEventListener('submit', (event) => {
		event.preventDefault();
		const formData = new FormData(authForm);
		const email = formData.get('email')?.toString().trim();
		const password = formData.get('password')?.toString();
		const confirmPassword = formData.get('confirm-password')?.toString();

		if (confirmPassword !== undefined && password !== confirmPassword) {
			showMessage('Passwords do not match.');
			return;
		}

		if (confirmPassword !== undefined) {
			localStorage.setItem(userStorageKey, JSON.stringify({
				name: formData.get('full-name'),
				email,
				password
			}));
			showMessage('Account created successfully.');
			return;
		}

		const savedUser = JSON.parse(localStorage.getItem(userStorageKey) || 'null');
		if (!savedUser || savedUser.email !== email || savedUser.password !== password) {
			showMessage('Email or password is incorrect.');
			return;
		}

		localStorage.setItem('ecommerce-logged-in', 'true');
		showMessage('Welcome back! You are now signed in.');
	});
}

function addToCart(button) {
	const productCard = button.closest('.product-card');

	if (!productCard) {
		return;
	}

	const name = productCard.querySelector('h3')?.textContent.trim();
	const priceText = productCard.querySelector('.price, .product-price')?.textContent || '';
	const price = Number.parseFloat(priceText.replace(/[^0-9.]/g, ''));

	if (!name || Number.isNaN(price)) {
		showMessage('Product information is incomplete.');
		return;
	}

	const cart = getCart();
	const existingProduct = cart.find((item) => item.name === name);

	if (existingProduct) {
		existingProduct.quantity += 1;
	} else {
		cart.push({ name, price, quantity: 1 });
	}

	saveCart(cart);
	showMessage(`${name} added to your cart.`);
}

function renderCart() {
	const cartContent = document.querySelector('#cart-content');

	if (!cartContent) {
		return;
	}

	const cart = getCart();

	if (cart.length === 0) {
		cartContent.innerHTML = `
			<div class="cart-empty">
				<h2>Your cart is empty</h2>
				<p>Add products from the store and they will appear here.</p>
				<a href="products.html" class="btn">Continue Shopping</a>
			</div>
		`;
		return;
	}

	const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);

	cartContent.innerHTML = `
		<div class="cart-items">
			${cart.map((item) => `
				<article class="cart-item">
					<div>
						<h2>${escapeHtml(item.name)}</h2>
						<p>$${item.price.toFixed(2)} each</p>
					</div>
					<div class="cart-item-actions">
						<div class="quantity-controls" aria-label="Quantity for ${escapeHtml(item.name)}">
							<button type="button" class="quantity-btn" data-action="decrease" data-name="${escapeHtml(item.name)}" aria-label="Decrease quantity">-</button>
							<span>${item.quantity}</span>
							<button type="button" class="quantity-btn" data-action="increase" data-name="${escapeHtml(item.name)}" aria-label="Increase quantity">+</button>
						</div>
						<strong>$${(item.price * item.quantity).toFixed(2)}</strong>
						<button type="button" class="remove-btn" data-action="remove" data-name="${escapeHtml(item.name)}">Remove</button>
					</div>
				</article>
			`).join('')}
		</div>
		<aside class="cart-summary">
			<h2>Order Summary</h2>
			<div class="cart-total"><span>Total</span><strong>$${total.toFixed(2)}</strong></div>
			<button type="button" class="btn checkout-btn" data-action="checkout">Proceed to Checkout</button>
			<button type="button" class="clear-cart-btn" data-action="clear">Clear Cart</button>
		</aside>
	`;
}

function escapeHtml(value) {
	const element = document.createElement('div');
	element.textContent = value;
	return element.innerHTML;
}

function updateCartItem(name, action) {
	const cart = getCart();
	const item = cart.find((cartItem) => cartItem.name === name);

	if (action === 'clear') {
		saveCart([]);
		renderCart();
		return;
	}

	if (!item) {
		return;
	}

	if (action === 'increase') {
		item.quantity += 1;
	}

	if (action === 'decrease') {
		item.quantity -= 1;
	}

	if (action === 'remove' || item.quantity < 1) {
		const itemIndex = cart.indexOf(item);
		cart.splice(itemIndex, 1);
	}

	saveCart(cart);
	renderCart();
}

document.addEventListener('DOMContentLoaded', () => {
	updateCartCount();
	renderCart();
	setupProductFeatures();
	setupAuthForms();

	document.addEventListener('click', (event) => {
		const addButton = event.target.closest('.add-to-cart');
		const wishlistButton = event.target.closest('.wishlist-btn');
		const cartAction = event.target.closest('[data-action]');

		if (wishlistButton) {
			toggleWishlist(wishlistButton);
			return;
		}

		if (cartAction) {
			const action = cartAction.dataset.action;

			if (action === 'checkout') {
				showMessage('Checkout will be available soon.');
				return;
			}

			updateCartItem(cartAction.dataset.name, action);
			return;
		}

		if (!addButton) {
			return;
		}

		event.preventDefault();
		addToCart(addButton);
	});
});
