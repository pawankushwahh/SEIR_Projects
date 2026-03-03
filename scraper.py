import sys
import requests


def get_html(url):
    try:
        if not url.startswith("http://") and not url.startswith("https://"): ## as some inputs like univ.sitare.org are not valid if we do not include the http or https
            url = "https://" + url

        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
        response.raise_for_status()
        return response.text
    except Exception:
        print("Failed to fettch the Page")
        sys.exit(1)


def title_of_page(html):
    html_lower = html.lower()    #will help to cover Title , title, TITLE etc
    start = html_lower.find("<title>")
    if start == -1:
        # return " -1"
        return ""

    end = html_lower.find("</title>", start)
    if end == -1:
        return ""
    
    l = len("<title>")

    return html[start + l:end].strip()


def main_body_text(html):
    html_lower = html.lower()
    start = html_lower.find("<body")
    if start == -1:
        return ""

    start = html_lower.find(">", start) + 1
    end = html_lower.rfind("</body>")
    if end == -1:
        content = html[start:]
    else:
        content = html[start:end]

    text = ""
    inside_tag = False

    for char in content:
        if char == "<":
            inside_tag = True
        elif char == ">":
            inside_tag = False
        elif not inside_tag:
            text += char
    lines1 = []

    all_lines = text.splitlines()


    for final_lines1 in all_lines:
        stripped_line = final_lines1.strip()
        if stripped_line != "":
            lines1.append(stripped_line)
            

    complete_body = " ".join(lines1)
    return complete_body

def All_links_to_page(html):
    links_till = []
    c_index = 0


    while True:
        c_index = html.find('href="', c_index)
        if c_index == -1:
            break

        start = c_index + len('href="')
        end = html.find('"', start)
        if end == -1:
            break
        link = html[start:end]


        if link and not link.startswith("#"):
            links_till.append(link)
        c_index = end
    return links_till

def main():
    if len(sys.argv) != 2:
        print("to use : write python scraper.py <url> in terminal")
        sys.exit(1)

    url = sys.argv[1]
    html = get_html(url)
    print(title_of_page(html))
    print(main_body_text(html))
    all_links = All_links_to_page(html)
    for link in all_links:
        print(link)
if __name__ == "__main__":
    main()
