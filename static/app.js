document.addEventListener('DOMContentLoaded', () => {
    const coffeeList = document.getElementById('coffee-list');

    // Fetch initial list
    fetchCoffees();

    async function fetchCoffees() {
        try {
            const response = await fetch('/api/coffees');
            if (response.ok) {
                const coffees = await response.json();
                renderCoffees(coffees);
            } else {
                coffeeList.innerHTML = '<div class="loading">Failed to load coffees.</div>';
            }
        } catch (error) {
            console.error('Error fetching coffees:', error);
            coffeeList.innerHTML = '<div class="loading">Error loading coffees. Please try again.</div>';
        }
    }

    function renderCoffees(coffees) {
        if (coffees.length === 0) {
            coffeeList.innerHTML = '<div class="loading">No coffees found.</div>';
            return;
        }

        coffeeList.innerHTML = '';
        
        coffees.forEach(coffee => {
            const card = document.createElement('div');
            card.className = 'coffee-card';
            
            const imageUrl = coffee.image_url || 'https://images.unsplash.com/photo-1497935586351-b67a49e012bf?auto=format&fit=crop&w=500&q=60';
            
            card.innerHTML = `
                <img src="${escapeHTML(imageUrl)}" alt="${escapeHTML(coffee.name)}" class="coffee-image">
                <div class="coffee-info">
                    <h2 class="coffee-name">${escapeHTML(coffee.name)}</h2>
                    <p class="coffee-description">${escapeHTML(coffee.description || '')}</p>
                </div>
                <div class="vote-section">
                    <div class="vote-count" id="vote-count-${coffee.id}">
                        ${coffee.votes} <span>votes</span>
                    </div>
                    <button class="vote-btn" data-id="${coffee.id}">Vote</button>
                </div>
            `;
            
            coffeeList.appendChild(card);
        });

        // Add event listeners to buttons
        document.querySelectorAll('.vote-btn').forEach(btn => {
            btn.addEventListener('click', handleVote);
        });
    }

    async function handleVote(event) {
        const btn = event.target;
        const coffeeId = btn.getAttribute('data-id');
        
        // Prevent spam clicking
        btn.disabled = true;
        
        try {
            const response = await fetch(`/api/coffees/${coffeeId}/vote`, {
                method: 'POST'
            });
            
            if (response.ok) {
                const result = await response.json();
                // Update specific vote count in UI
                const countDisplay = document.getElementById(`vote-count-${coffeeId}`);
                if (countDisplay) {
                    countDisplay.innerHTML = `${result.votes} <span>votes</span>`;
                }
            } else {
                alert('Failed to register vote.');
            }
        } catch (error) {
            console.error('Error voting:', error);
            alert('Error connecting to server.');
        } finally {
            // Re-enable button
            btn.disabled = false;
        }
    }

    function escapeHTML(str) {
        return str.replace(/[&<>'"]/g, 
            tag => ({
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                "'": '&#39;',
                '"': '&quot;'
            }[tag])
        );
    }
});
