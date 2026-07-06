import json
from parsel import Selector

# //div[@class="side_categories"]//a/@href

base_url = "http://books.toscrape.com/"


def extract_href(html):
    selector = Selector(html)
    hrefs = selector.xpath('//div[@class="side_categories"]//a/@href').getall()
    return [base_url + href for href in hrefs]


def main():
    with open("booktoscrape.html", "r", encoding="utf-8") as f:
        html = f.read()
        data = {"hrefs": extract_href(html)}

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print("Output written to output.json")


if __name__ == "__main__":
    main()
