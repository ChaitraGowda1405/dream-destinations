import re
import json

with open('customer.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all destination blocks
dest_pattern = re.compile(r'<!--\s*([A-Z\s]+)\s*-->\s*<a href="[^"]+" class="destination-link">[\s\S]*?</a>', re.IGNORECASE)

dest_images = {}

def process_match(m):
    block = m.group(0)
    dest_name = m.group(1).strip()
    
    # Extract all img src
    img_urls = re.findall(r'<img[^>]+src="([^"]+)"', block)
    if not img_urls:
        return block
    
    dest_images[dest_name.lower()] = img_urls
    
    # Reconstruct the original HTML structure but with data-dest
    # We need to extract the href
    href_m = re.search(r'href="([^"]+)"', block)
    href = href_m.group(1) if href_m else "#"
    
    # We need to extract the card-content div
    content_m = re.search(r'<div class="card-content">[\s\S]*?(?=</a>)', block)
    if content_m:
        card_content = content_m.group(0)
        # Ensure there are no extra unclosed divs (if any missing div caused an issue)
        # We will just close the </div> of card-content and </div> of card
        # The regex captured up to </a>, so we just use it
        # Actually, let's capture precisely card-content content
        inner_content_m = re.search(r'<div class="card-content">([\s\S]*?)</div>\s*</div>\s*(?=</a>|<!--)', block)
        if not inner_content_m:
            inner_content_m = re.search(r'<div class="card-content">([\s\S]*)', block)
            if inner_content_m:
                # We fix the missing divs by reconstructing perfectly
                # Wait, better to just extract elements: h3, tags, mini-details, price, btn
                h3_m = re.search(r'<h3>(.*?)</h3>', block)
                h3 = h3_m.group(1) if h3_m else dest_name.title()
                
                tag_m = re.search(r'<p class="destination-tag">([\s\S]*?)</p>', block)
                tag = tag_m.group(1).strip() if tag_m else ""
                
                md_m = re.search(r'<div class="mini-details">([\s\S]*?)</div>', block)
                md = md_m.group(1).strip() if md_m else ""
                
                price_m = re.search(r'<p class="destination-price">([\s\S]*?)</p>', block)
                price = price_m.group(1).strip() if price_m else ""
                
                btn_m = re.search(r'<button class="explore-btn">([\s\S]*?)</button>', block)
                btn = btn_m.group(1).strip() if btn_m else "Explore Package →"
                
                new_block = f"""        <!-- {dest_name.upper()} -->
        <a href="{href}" class="destination-link">
            <div class="card">
                <img src="{img_urls[0]}" class="dest-photo" data-dest="{dest_name.lower()}" style="transition: opacity 0.5s ease-in-out;">

                <div class="card-content">
                    <h3>{h3}</h3>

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
        </a>"""
                return new_block
    return block

new_content = dest_pattern.sub(process_match, content)

# Remove the old slideshow CSS/JS if any
new_content = re.sub(r'/\* =========================================\s*SLIDESHOW SYSTEM\s*========================================= \*/[\s\S]*?document\.querySelectorAll\(\'\.slideshow\'\)[\s\S]*?\}\);', '', new_content)

# Add our new JS
js_code = f"""/* =========================================
   DYNAMIC PHOTO SYSTEM
========================================= */
const destImages = {json.dumps(dest_images, indent=4)};

document.querySelectorAll('.dest-photo').forEach(img => {{
    const dest = img.getAttribute('data-dest');
    if(destImages[dest] && destImages[dest].length > 1) {{
        let currentIdx = 0;
        setInterval(() => {{
            img.style.opacity = 0;
            setTimeout(() => {{
                currentIdx = (currentIdx + 1) % destImages[dest].length;
                img.src = destImages[dest][currentIdx];
                img.style.opacity = 1;
            }}, 500); // Wait for fade out
        }}, 3000); // 3 seconds interval
    }}
}});"""

new_content = new_content.replace('</script>', js_code + '\n</script>')

with open('customer.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("Updated customer.html")
