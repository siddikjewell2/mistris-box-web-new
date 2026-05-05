import requests
from bs4 import BeautifulSoup
import re
import uuid
from django.core.files.base import ContentFile

def scrape_product_data(url):
    """
    DearBD এবং অন্যান্য সাইট থেকে পণ্যের ডাটা সংগ্রহ করে
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # ============= পণ্যের নাম =============
        name = None
        name_selectors = ['h1.product-title', 'h1.product-name', '.product_title', 'h1']
        for selector in name_selectors:
            element = soup.select_one(selector)
            if element:
                name = element.text.strip()
                break
        
        if not name:
            title = soup.find('title')
            if title:
                name = title.text.split('|')[0].strip()
        
        # ============= দাম =============
        price = 100  # ডিফল্ট দাম
        price_selectors = ['.price .amount', '.product-price', '[itemprop="price"]', '.current-price', '.price-amount']
        for selector in price_selectors:
            element = soup.select_one(selector)
            if element:
                price_text = element.text.strip()
                numbers = re.findall(r'[\d,]+\.?\d*', price_text)
                if numbers:
                    price_str = numbers[0].replace(',', '')
                    try:
                        price = float(price_str)
                        break
                    except:
                        pass
        
        # ============= বিবরণ =============
        description = "No description available"
        desc_selectors = ['.product-description', '.description', '[itemprop="description"]', '.product-details']
        for selector in desc_selectors:
            element = soup.select_one(selector)
            if element:
                description = element.text.strip()[:500]
                break
        
        # ============= ছবি ডাউনলোড করা =============
        image_url = None
        image_content = None
        img_selectors = ['.product-image img', '.woocommerce-product-gallery img', 'img[itemprop="image"]', '.attachment-shop-single']
        for selector in img_selectors:
            element = soup.select_one(selector)
            if element:
                image_url = element.get('src') or element.get('data-src')
                if image_url and not image_url.startswith('http'):
                    if image_url.startswith('//'):
                        image_url = 'https:' + image_url
                    elif image_url.startswith('/'):
                        image_url = 'https://www.dearbd.com' + image_url
                if image_url:
                    # ছবি ডাউনলোড করুন
                    try:
                        img_response = requests.get(image_url, headers=headers, timeout=15)
                        if img_response.status_code == 200:
                            image_content = img_response.content
                    except:
                        pass
                    break
        
        return {
            'name': name or 'Unknown Product',
            'price': price,
            'description': description,
            'image_url': image_url,
            'image_content': image_content,  # ছবির কন্টেন্ট
            'source_url': url,
            'success': name is not None
        }
        
    except Exception as e:
        print(f"Scraping error: {e}")
        return {
            'success': False,
            'error': str(e),
            'source_url': url
        }