import re

with open('customer.html', 'r', encoding='utf-8') as f:
    content = f.read()

destinations_json = '''
        const defaultDestinations = [
            {
                id: 'paris',
                name: 'Paris',
                tag: 'Romantic • Luxury • Europe',
                rating: '⭐ 4.9',
                days: 5,
                price: 'Starting from ₹1,20,000',
                images: [
                    'https://www.elephantstock.com/cdn/shop/collections/eiffel-tower-paris-wall-art.jpg?v=1650446854&width=1080',
                    'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1431274151480-c116c68350df?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1520939817895-060bdaf4fe1b?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'maldives',
                name: 'Maldives',
                tag: 'Beaches • Honeymoon • Luxury',
                rating: '⭐ 4.8',
                days: 4,
                price: 'Starting from ₹95,000',
                images: [
                    'https://tse3.mm.bing.net/th/id/OIP.Fc25JoY9lQuMh185ENrjewHaE7?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3',
                    'https://images.unsplash.com/photo-1514282401047-d79a71a590e8?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1573843981267-be1999ff37cd?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'dubai',
                name: 'Dubai',
                tag: 'Adventure • Shopping • Luxury',
                rating: '⭐ 4.7',
                days: 6,
                price: 'Starting from ₹85,000',
                images: [
                    'https://tse3.mm.bing.net/th/id/OIP.7TGrX5UdzRHQL_VZRgGQ-gHaFj?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3',
                    'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1582672060624-9cea63137ceb?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1512632578888-169bb1346af1?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1526495124232-a04e184b168c?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'switzerland',
                name: 'Switzerland',
                tag: 'Mountains • Snow • Scenic',
                rating: '⭐ 5.0',
                days: 7,
                price: 'Starting from ₹1,80,000',
                images: [
                    'https://www.winetraveler.com/wp-content/uploads/2023/03/prettiest-swiss-mountain-villages-to-visit.jpg',
                    'https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1495562569060-2eec283d3391?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1518098268026-4e89f1a2cb8e?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'bali',
                name: 'Bali',
                tag: 'Relaxation • Nature • Couples',
                rating: '⭐ 4.8',
                days: 5,
                price: 'Starting from ₹70,000',
                images: [
                    'https://d22ir9aoo7cbf6.cloudfront.net/wp-content/uploads/sites/4/2019/08/Ulun-Danu-Beratan-in-Bedugul-Bali-Indonesia-.jpg',
                    'https://images.unsplash.com/photo-1537996194471-e657df975ab4?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1554481923-a6918bd997bc?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1518548419970-58716908a8a6?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'italy',
                name: 'Italy',
                tag: 'Romance • History • Luxury',
                rating: '⭐ 4.9',
                days: 6,
                price: 'Starting from ₹1,35,000',
                images: [
                    'https://images.unsplash.com/photo-1525874684015-58379d421a52?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1516483638261-f40889d04022?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1498503182468-3b51cbb6cb24?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1471874620862-2eb282c0b798?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'london',
                name: 'London',
                tag: 'Heritage • Culture • City',
                rating: '⭐ 4.8',
                days: 6,
                price: 'Starting from ₹1,40,000',
                images: [
                    'https://www.startupblink.com/blog/wp-content/uploads/2015/07/london-1024x719-1.jpg',
                    'https://images.unsplash.com/photo-1513635269975-5969336ac1cb?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1529655683826-aba9b3e77383?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1b?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1520986606214-8b456906c813?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'tokyo',
                name: 'Tokyo',
                tag: 'Technology • Food • Culture',
                rating: '⭐ 4.9',
                days: 5,
                price: 'Starting from ₹1,10,000',
                images: [
                    'https://static.toiimg.com/photo/57961644/.jpg',
                    'https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1536098561742-ca998e48cbcc?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1554797589-7241f4bce4f9?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            },
            {
                id: 'singapore',
                name: 'Singapore',
                tag: 'Modern • Family • Attractions',
                rating: '⭐ 4.7',
                days: 4,
                price: 'Starting from ₹90,000',
                images: [
                    'https://t3.ftcdn.net/jpg/00/77/16/10/240_F_77161061_FdevXEertWnL3j7yeYCpH3xfD823cibi.jpg',
                    'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1565967511849-76a60a516170?q=80&w=1200&auto=format&fit=crop',
                    'https://images.unsplash.com/photo-1546436836-07a91091f160?q=80&w=1200&auto=format&fit=crop'
                ],
                isHidden: false
            }
        ];

        let destinationsData = JSON.parse(localStorage.getItem('destinationsData'));
        if (!destinationsData) {
            destinationsData = defaultDestinations;
            localStorage.setItem('destinationsData', JSON.stringify(destinationsData));
        }
'''

# 1. Clear out destination-grid content
content = re.sub(r'<div class="destination-grid">[\s\S]*?</div>', r'<div class="destination-grid" id="destinationGrid">\n        </div>', content)

# 2. Clear out destinationSelect options except the first
content = re.sub(r'<select name="destination" id="destinationSelect" required>[\s\S]*?</select>', 
'''<select name="destination" id="destinationSelect" required>
                            <option value="">Select destination</option>
                        </select>''', content)

# 3. Inject JS at the beginning of the script tag
script_start = r'<script>'
content = content.replace(script_start, script_start + '\n' + destinations_json)

# 4. Remove hardcoded destinationDays logic and update it to dynamic logic
content = re.sub(r'const destinationDays = \{[\s\S]*?\};', '', content)

dynamic_render_js = '''
        const destinationDays = {};
        destinationsData.forEach(d => {
            if (!d.isHidden) {
                destinationDays[d.name] = d.days;
            }
        });

        /* RENDER CARDS */
        const grid = document.getElementById("destinationGrid");
        if (grid) {
            destinationsData.filter(d => !d.isHidden).forEach(d => {
                let imgsHtml = '';
                d.images.forEach((img, index) => {
                    imgsHtml += `<img src="${img}" class="slide ${index === 0 ? 'active' : ''}">`;
                });

                grid.innerHTML += `
                    <a href="Packages/${d.name}.html" class="destination-link">
                        <div class="card">
                            <div class="slideshow">
                                ${imgsHtml}
                            </div>
                            <div class="card-content">
                                <h3>${d.name}</h3>
                                <p class="destination-tag">${d.tag}</p>
                                <div class="mini-details">
                                    <span>${d.rating}</span>
                                    <span>${d.days} Days</span>
                                </div>
                                <p class="destination-price">${d.price}</p>
                                <button class="explore-btn">Explore Package →</button>
                            </div>
                        </div>
                    </a>
                `;
            });
        }

        /* RENDER SELECT DROPDOWN */
        const destinationSelect = document.getElementById("destinationSelect");
        if (destinationSelect) {
            destinationsData.filter(d => !d.isHidden).forEach(d => {
                destinationSelect.innerHTML += `<option value="${d.name}">${d.name}</option>`;
            });
        }
'''

content = content.replace('/* =========================================\n           DESTINATION DAYS SYSTEM\n        ========================================= */', 
'/* =========================================\n           DESTINATION DYNAMIC SYSTEM\n        ========================================= */\n' + dynamic_render_js)

with open('customer.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('Dynamic customer.html completed')
