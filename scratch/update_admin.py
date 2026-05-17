import re

with open('admin.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Insert HTML for Manage Destinations
# Let's insert it right after the BOOKING TABLE section ends (</section>)
manage_html = '''
<!-- MANAGE DESTINATIONS -->
<section>
    <h2 class="section-title">Manage Destinations</h2>
    <div class="admin-dest-controls">
        <form id="addDestForm" class="add-dest-form">
            <h3>Add New Destination</h3>
            <div class="form-row">
                <input type="text" id="newDestName" placeholder="Name (e.g. Rome)" required>
                <input type="number" id="newDestDays" placeholder="Days" required>
                <input type="text" id="newDestPrice" placeholder="Price (e.g. Starting from ₹1,00,000)" required>
            </div>
            <div class="form-row">
                <input type="text" id="newDestTag" placeholder="Tag (e.g. Historic • Romance)" required>
                <input type="text" id="newDestRating" placeholder="Rating (e.g. ⭐ 4.9)" required>
            </div>
            <div class="form-row">
                <input type="url" id="newDestImg1" placeholder="Image URL 1" required>
                <input type="url" id="newDestImg2" placeholder="Image URL 2" required>
                <input type="url" id="newDestImg3" placeholder="Image URL 3" required>
            </div>
            <div class="form-row">
                <input type="url" id="newDestImg4" placeholder="Image URL 4" required>
                <input type="url" id="newDestImg5" placeholder="Image URL 5" required>
                <button type="submit" class="btn">Add Destination</button>
            </div>
        </form>

        <table class="admin-table dest-table">
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Days</th>
                    <th>Price</th>
                    <th>Status</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody id="destTableBody"></tbody>
        </table>
    </div>
</section>
'''

# Find the end of the booking table section
match = re.search(r'</section>\s*<script>', content)
if match:
    # Insert before <script>
    idx = content.rfind('</section>', 0, match.end() - 8)
    if idx != -1:
        content = content[:idx+10] + '\n' + manage_html + '\n' + content[idx+10:]

# 2. Insert JavaScript for Manage Destinations
# Let's insert it before the closing </script> tag
manage_js = '''
/* =========================
   MANAGE DESTINATIONS
========================= */

const defaultDestinations = [
    {
        id: 'paris', name: 'Paris', tag: 'Romantic • Luxury • Europe', rating: '⭐ 4.9', days: 5, price: 'Starting from ₹1,20,000',
        images: ['https://www.elephantstock.com/cdn/shop/collections/eiffel-tower-paris-wall-art.jpg?v=1650446854&width=1080', 'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1431274151480-c116c68350df?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1520939817895-060bdaf4fe1b?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'maldives', name: 'Maldives', tag: 'Beaches • Honeymoon • Luxury', rating: '⭐ 4.8', days: 4, price: 'Starting from ₹95,000',
        images: ['https://tse3.mm.bing.net/th/id/OIP.Fc25JoY9lQuMh185ENrjewHaE7?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3', 'https://images.unsplash.com/photo-1514282401047-d79a71a590e8?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1573843981267-be1999ff37cd?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'dubai', name: 'Dubai', tag: 'Adventure • Shopping • Luxury', rating: '⭐ 4.7', days: 6, price: 'Starting from ₹85,000',
        images: ['https://tse3.mm.bing.net/th/id/OIP.7TGrX5UdzRHQL_VZRgGQ-gHaFj?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3', 'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1582672060624-9cea63137ceb?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1512632578888-169bb1346af1?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1526495124232-a04e184b168c?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'switzerland', name: 'Switzerland', tag: 'Mountains • Snow • Scenic', rating: '⭐ 5.0', days: 7, price: 'Starting from ₹1,80,000',
        images: ['https://www.winetraveler.com/wp-content/uploads/2023/03/prettiest-swiss-mountain-villages-to-visit.jpg', 'https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1495562569060-2eec283d3391?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1518098268026-4e89f1a2cb8e?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'bali', name: 'Bali', tag: 'Relaxation • Nature • Couples', rating: '⭐ 4.8', days: 5, price: 'Starting from ₹70,000',
        images: ['https://d22ir9aoo7cbf6.cloudfront.net/wp-content/uploads/sites/4/2019/08/Ulun-Danu-Beratan-in-Bedugul-Bali-Indonesia-.jpg', 'https://images.unsplash.com/photo-1537996194471-e657df975ab4?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1554481923-a6918bd997bc?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1518548419970-58716908a8a6?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'italy', name: 'Italy', tag: 'Romance • History • Luxury', rating: '⭐ 4.9', days: 6, price: 'Starting from ₹1,35,000',
        images: ['https://images.unsplash.com/photo-1525874684015-58379d421a52?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1516483638261-f40889d04022?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1498503182468-3b51cbb6cb24?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1471874620862-2eb282c0b798?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'london', name: 'London', tag: 'Heritage • Culture • City', rating: '⭐ 4.8', days: 6, price: 'Starting from ₹1,40,000',
        images: ['https://www.startupblink.com/blog/wp-content/uploads/2015/07/london-1024x719-1.jpg', 'https://images.unsplash.com/photo-1513635269975-5969336ac1cb?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1529655683826-aba9b3e77383?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1b?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1520986606214-8b456906c813?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'tokyo', name: 'Tokyo', tag: 'Technology • Food • Culture', rating: '⭐ 4.9', days: 5, price: 'Starting from ₹1,10,000',
        images: ['https://static.toiimg.com/photo/57961644/.jpg', 'https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1536098561742-ca998e48cbcc?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1554797589-7241f4bce4f9?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    },
    {
        id: 'singapore', name: 'Singapore', tag: 'Modern • Family • Attractions', rating: '⭐ 4.7', days: 4, price: 'Starting from ₹90,000',
        images: ['https://t3.ftcdn.net/jpg/00/77/16/10/240_F_77161061_FdevXEertWnL3j7yeYCpH3xfD823cibi.jpg', 'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1565967511849-76a60a516170?q=80&w=1200&auto=format&fit=crop', 'https://images.unsplash.com/photo-1546436836-07a91091f160?q=80&w=1200&auto=format&fit=crop'], isHidden: false
    }
];

function loadDestinationsAdmin() {
    let dests = JSON.parse(localStorage.getItem('destinationsData'));
    if (!dests) {
        dests = defaultDestinations;
        localStorage.setItem('destinationsData', JSON.stringify(dests));
    }
    
    const tbody = document.getElementById('destTableBody');
    if(!tbody) return;
    tbody.innerHTML = '';

    dests.forEach((d, index) => {
        tbody.innerHTML += `
            <tr>
                <td>${d.name}</td>
                <td>${d.days} Days</td>
                <td>${d.price}</td>
                <td><span style="color: ${d.isHidden ? '#e84545' : '#008fa3'}; font-weight: bold;">${d.isHidden ? 'Hidden' : 'Visible'}</span></td>
                <td>
                    <button onclick="toggleHideDest(${index})" class="action-btn ${d.isHidden ? 'unhide-btn' : 'hide-btn'}">
                        ${d.isHidden ? 'Unhide' : 'Hide'}
                    </button>
                    <button onclick="deleteDest(${index})" class="action-btn delete-btn">Delete</button>
                </td>
            </tr>
        `;
    });
}

function toggleHideDest(index) {
    let dests = JSON.parse(localStorage.getItem('destinationsData')) || [];
    if(dests[index]) {
        dests[index].isHidden = !dests[index].isHidden;
        localStorage.setItem('destinationsData', JSON.stringify(dests));
        loadDestinationsAdmin();
    }
}

function deleteDest(index) {
    if(!confirm("Are you sure you want to delete this destination?")) return;
    let dests = JSON.parse(localStorage.getItem('destinationsData')) || [];
    if(dests[index]) {
        dests.splice(index, 1);
        localStorage.setItem('destinationsData', JSON.stringify(dests));
        loadDestinationsAdmin();
    }
}

document.addEventListener('DOMContentLoaded', () => {
    loadDestinationsAdmin();
    
    const form = document.getElementById('addDestForm');
    if(form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            let dests = JSON.parse(localStorage.getItem('destinationsData')) || [];
            
            const newDest = {
                id: document.getElementById('newDestName').value.toLowerCase().replace(/\\s+/g, '-'),
                name: document.getElementById('newDestName').value,
                tag: document.getElementById('newDestTag').value,
                rating: document.getElementById('newDestRating').value,
                days: parseInt(document.getElementById('newDestDays').value),
                price: document.getElementById('newDestPrice').value,
                images: [
                    document.getElementById('newDestImg1').value,
                    document.getElementById('newDestImg2').value,
                    document.getElementById('newDestImg3').value,
                    document.getElementById('newDestImg4').value,
                    document.getElementById('newDestImg5').value
                ],
                isHidden: false
            };
            
            dests.push(newDest);
            localStorage.setItem('destinationsData', JSON.stringify(dests));
            loadDestinationsAdmin();
            form.reset();
            alert("New destination added successfully!");
        });
    }
});
'''

idx_script_end = content.rfind('</script>')
if idx_script_end != -1:
    content = content[:idx_script_end] + manage_js + '\n' + content[idx_script_end:]

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('admin.html updated successfully')
