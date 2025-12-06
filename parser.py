from bs4 import BeautifulSoup
import json
import re

def parse_cases(html_path='cases.html'):
    with open(html_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')
    
    cases = []
    seen_urls = set()
    base_url = "https://ads.vk.com"
    
    all_links = soup.find_all('a', href=True)
    
    for link in all_links:
        url = link['href']
        
        if not url or url.startswith('#') or 'javascript:' in url:
            continue
            
        if not ('/cases/' in url or '/case' in url):
            continue
        
        if url.startswith('/'):
            url = f"{base_url}{url}"
        elif not url.startswith('http'):
            url = f"{base_url}/{url}"
        
        if url in seen_urls:
            continue
        seen_urls.add(url)
        
        full_text = link.get_text(separator=' ', strip=True)
        
        if full_text == 'Кейсы' and '/cases' in url and not '/cases/' in url:
            continue
        
        date_match = re.match(r'^(\d{2}\.\d{2}\.\d{4})', full_text)
        date = date_match.group(1) if date_match else None
        
        if date:
            clean_title = full_text[len(date):].strip()
        else:
            clean_title = full_text
        
        clean_title = re.sub(r'Подробнее.*$', '', clean_title).strip()
        
        words = clean_title.split()
        if len(words) > 3:
            last_word = words[-1]
            if clean_title.count(last_word) > 1:
                clean_title = clean_title.rsplit(last_word, 1)[0].strip()
        
        if len(clean_title) > 200:
            clean_title = clean_title[:197] + '...'
        
        cases.append({
            'title': clean_title,
            'url': url,
            'date': date
        })
    
    cases.sort(key=lambda x: x['date'] if x['date'] else '', reverse=True)
    
    with open('cases.json', 'w', encoding='utf-8') as f:
        json.dump(cases, f, ensure_ascii=False, indent=2)
    
    print(f"Сохранено {len(cases)} кейсов в cases.json")
    
    print("\nПервые 5 кейсов:")
    for i, case in enumerate(cases[:5], 1):
        title = case['title'][:60] + '...' if len(case['title']) > 60 else case['title']
        print(f"{i}. {title}")
        print(f"   Дата: {case['date'] or 'Не указана'}")
    
    return cases

if __name__ == '__main__':
    parse_cases()