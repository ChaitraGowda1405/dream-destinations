import re

with open('customer.html', 'r', encoding='utf-8') as f:
    content = f.read()

destinations = [
    {
        'id': 'PARIS',
        'href': 'Packages/Paris.html',
        'name': 'Paris',
        'tag': 'Romantic • Luxury • Europe',
        'rating': '⭐ 4.9',
        'days': '5 Days',
        'price': 'Starting from ₹1,20,000',
        'images': [
            'https://www.elephantstock.com/cdn/shop/collections/eiffel-tower-paris-wall-art.jpg?v=1650446854&width=1080',
            'https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1431274151480-c116c68350df?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1520939817895-060bdaf4fe1b?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'MALDIVES',
        'href': 'Packages/Maldives.html',
        'name': 'Maldives',
        'tag': 'Beaches • Honeymoon • Luxury',
        'rating': '⭐ 4.8',
        'days': '4 Days',
        'price': 'Starting from ₹95,000',
        'images': [
            'https://tse3.mm.bing.net/th/id/OIP.Fc25JoY9lQuMh185ENrjewHaE7?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3',
            'https://images.unsplash.com/photo-1514282401047-d79a71a590e8?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1573843981267-be1999ff37cd?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'DUBAI',
        'href': 'Packages/Dubai.html',
        'name': 'Dubai',
        'tag': 'Adventure • Shopping • Luxury',
        'rating': '⭐ 4.7',
        'days': '6 Days',
        'price': 'Starting from ₹85,000',
        'images': [
            'https://tse3.mm.bing.net/th/id/OIP.7TGrX5UdzRHQL_VZRgGQ-gHaFj?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3',
            'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1582672060624-9cea63137ceb?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1512632578888-169bb1346af1?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1526495124232-a04e184b168c?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'SWITZERLAND',
        'href': 'Packages/Switzerland.html',
        'name': 'Switzerland',
        'tag': 'Mountains • Snow • Scenic',
        'rating': '⭐ 5.0',
        'days': '7 Days',
        'price': 'Starting from ₹1,80,000',
        'images': [
            'https://www.winetraveler.com/wp-content/uploads/2023/03/prettiest-swiss-mountain-villages-to-visit.jpg',
            'https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1495562569060-2eec283d3391?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1518098268026-4e89f1a2cb8e?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'BALI',
        'href': 'Packages/Bali.html',
        'name': 'Bali',
        'tag': 'Relaxation • Nature • Couples',
        'rating': '⭐ 4.8',
        'days': '5 Days',
        'price': 'Starting from ₹70,000',
        'images': [
            'https://d22ir9aoo7cbf6.cloudfront.net/wp-content/uploads/sites/4/2019/08/Ulun-Danu-Beratan-in-Bedugul-Bali-Indonesia-.jpg',
            'https://images.unsplash.com/photo-1537996194471-e657df975ab4?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1554481923-a6918bd997bc?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1518548419970-58716908a8a6?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'GOA',
        'href': 'Packages/Italy.html',
        'name': 'Italy',
        'tag': 'Romance • History • Luxury',
        'rating': '⭐ 4.9',
        'days': '6 Days',
        'price': 'Starting from ₹1,35,000',
        'images': [
            'https://images.unsplash.com/photo-1525874684015-58379d421a52?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1516483638261-f40889d04022?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1498503182468-3b51cbb6cb24?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1471874620862-2eb282c0b798?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'LONDON',
        'href': 'Packages/London.html',
        'name': 'London',
        'tag': 'Heritage • Culture • City',
        'rating': '⭐ 4.8',
        'days': '6 Days',
        'price': 'Starting from ₹1,40,000',
        'images': [
            'https://www.startupblink.com/blog/wp-content/uploads/2015/07/london-1024x719-1.jpg',
            'https://images.unsplash.com/photo-1513635269975-5969336ac1cb?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1529655683826-aba9b3e77383?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1b?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1520986606214-8b456906c813?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'TOKYO',
        'href': 'Packages/Tokyo.html',
        'name': 'Tokyo',
        'tag': 'Technology • Food • Culture',
        'rating': '⭐ 4.9',
        'days': '5 Days',
        'price': 'Starting from ₹1,10,000',
        'images': [
            'https://static.toiimg.com/photo/57961644/.jpg',
            'https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1536098561742-ca998e48cbcc?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1554797589-7241f4bce4f9?q=80&w=1200&auto=format&fit=crop'
        ]
    },
    {
        'id': 'SINGAPORE',
        'href': 'Packages/Singapore.html',
        'name': 'Singapore',
        'tag': 'Modern • Family • Attractions',
        'rating': '⭐ 4.7',
        'days': '4 Days',
        'price': 'Starting from ₹90,000',
        'images': [
            'https://t3.ftcdn.net/jpg/00/77/16/10/240_F_77161061_FdevXEertWnL3j7yeYCpH3xfD823cibi.jpg',
            'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1565967511849-76a60a516170?q=80&w=1200&auto=format&fit=crop',
            'https://images.unsplash.com/photo-1546436836-07a91091f160?q=80&w=1200&auto=format&fit=crop'
        ]
    }
]

grid_html = '<div class="destination-grid">\n'
for d in destinations:
    imgs_html = ''
    for i, img in enumerate(d['images']):
        active = ' active' if i == 0 else ''
        imgs_html += f'                        <img src="{img}" class="slide{active}">\n'
    
    card_html = f'''
            <!-- {d['id']} -->
            <a href="{d['href']}" class="destination-link">
                <div class="card">
                    <div class="slideshow">
{imgs_html.rstrip()}
                    </div>

                    <div class="card-content">
                        <h3>{d['name']}</h3>

                        <p class="destination-tag">
                            {d['tag']}
                        </p>

                        <div class="mini-details">
                            <span>{d['rating']}</span>
                            <span>{d['days']}</span>
                        </div>

                        <p class="destination-price">
                            {d['price']}
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>'''
    grid_html += card_html

grid_html += '\n\n        </div>'

# Remove everything inside <section> that contains choose_destination up to </section> 
# to clean up the duplicated mess
import re

# Match the <div class="destination-grid"> up to the end of the section that contains it.
# Actually, since it's completely messed up with nested <a href> and <div>
# Let's replace the whole section manually. We can find `<h2 class="section-title" data-translate="choose_destination">`
# and replace everything from `<div class="destination-grid">` up to `<!-- PACKAGE SECTION -->`

start_marker = '<div class="destination-grid">'
end_marker = '<!-- PACKAGE SECTION -->'

idx_start = content.find(start_marker)
idx_end = content.find(end_marker)

if idx_start != -1 and idx_end != -1:
    new_content = content[:idx_start] + grid_html + '\n    </section>\n\n    ' + content[idx_end:]
    with open('customer.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Replaced grid successfully!")
else:
    print("Could not find markers.")
