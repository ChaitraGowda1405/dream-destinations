import re

with open('customer.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Define the extra images
extra_images = {
    'Paris': [
        'https://images.unsplash.com/photo-1431274151480-c116c68350df?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1520939817895-060bdaf4fe1b?q=80&w=1200&auto=format&fit=crop'
    ],
    'Maldives': [
        'https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1200&auto=format&fit=crop'
    ],
    'Dubai': [
        'https://images.unsplash.com/photo-1512632578888-169bb1346af1?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1526495124232-a04e184b168c?q=80&w=1200&auto=format&fit=crop'
    ],
    'Switzerland': [
        'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1518098268026-4e89f1a2cb8e?q=80&w=1200&auto=format&fit=crop'
    ],
    'Bali': [
        'https://images.unsplash.com/photo-1518548419970-58716908a8a6?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?q=80&w=1200&auto=format&fit=crop'
    ],
    'Italy': [
        'https://images.unsplash.com/photo-1498503182468-3b51cbb6cb24?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1516483638261-f40889d04022?q=80&w=1200&auto=format&fit=crop'
    ],
    'London': [
        'https://images.unsplash.com/photo-1513635269975-5969336ac1cb?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1b?q=80&w=1200&auto=format&fit=crop'
    ],
    'Tokyo': [
        'https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?q=80&w=1200&auto=format&fit=crop'
    ],
    'Singapore': [
        'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&auto=format&fit=crop',
        'https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?q=80&w=1200&auto=format&fit=crop'
    ]
}

def fix_block(match):
    block = match.group(0)
    dest_name_m = re.search(r'<!--\s*([A-Z\s]+)\s*-->', block)
    if not dest_name_m:
        return block
    dest_name = dest_name_m.group(1).strip().title()
    
    h3_m = re.search(r'<h3>(.*?)</h3>', block)
    dest_key = h3_m.group(1).strip() if h3_m else dest_name
    if dest_key == 'Goa':
        dest_key = 'Italy' # the html has Italy but comment says GOA

    # Extract all img tags
    img_urls = re.findall(r'<img[^>]+src="([^"]+)"', block)
    # Filter out empty or duplicate urls in the original block
    unique_imgs = []
    for u in img_urls:
        if u not in unique_imgs:
            unique_imgs.append(u)
    
    # Add extra images
    if dest_key in extra_images:
        for ex in extra_images[dest_key]:
            if ex not in unique_imgs:
                unique_imgs.append(ex)
                
    # Extract structural info
    href_m = re.search(r'href="([^"]+)"', block)
    href = href_m.group(1) if href_m else '#'
    
    tag_m = re.search(r'<p class="destination-tag">\s*([\s\S]*?)\s*</p>', block)
    tag = tag_m.group(1).strip() if tag_m else ''
    
    md_m = re.search(r'<div class="mini-details">\s*([\s\S]*?)\s*</div>', block)
    md = md_m.group(1).strip() if md_m else ''
    
    price_m = re.search(r'<p class="destination-price">\s*([\s\S]*?)\s*</p>', block)
    price = price_m.group(1).strip() if price_m else ''
    
    btn_m = re.search(r'<button class="explore-btn">\s*([\s\S]*?)\s*</button>', block)
    btn = btn_m.group(1).strip() if btn_m else 'Explore Package →'

    # Reconstruct perfectly formatted block
    imgs_html = ''
    for i, u in enumerate(unique_imgs):
        active = ' active' if i == 0 else ''
        imgs_html += f'                        <img src="{u}" class="slide{active}">\n'
    
    new_block = f'''            <!-- {dest_name.upper()} -->
            <a href="{href}" class="destination-link">
                <div class="card">
                    <div class="slideshow">
{imgs_html.rstrip()}
                    </div>

                    <div class="card-content">
                        <h3>{dest_key}</h3>

                        <p class="destination-tag">
                            {tag}
                        </p>

                        <div class="mini-details">
                            {md}
                        </div>

                        <p class="destination-price">
                            {price}
                        </p>

                        <button class="explore-btn">
                            {btn}
                        </button>
                    </div>
                </div>
            </a>'''
    return new_block

# Paris is missing the closing </a> perhaps, so the regex might eat too much or fail
# Let's split by <!-- and process each destination instead
new_content = re.sub(r'<!--\s*[A-Z\s]+\s*-->[\s\S]*?(?=<!--\s*[A-Z\s]+\s*-->|</div)', fix_block, content)

with open('customer.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
print('Done!')
