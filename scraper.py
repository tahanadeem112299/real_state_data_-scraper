from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pandas
import time
print("Welcome.......\nYour Script is running")
options = Options()
options.add_argument('--headless')  
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
driver=webdriver.Chrome(options=options)
price=[]
facilities=[]
dates=[]
for i in range(1,16):
    url=f"https://www.rightmove.co.uk/house-prices/london.html?pageNumber={i}"
    driver.get(url)
    time.sleep(3)
    code=driver.page_source
    soup=BeautifulSoup(code, 'html.parser')
    titles=soup.find_all('div',class_='U_bIwRI2FjLNv4ZUFwda')
    prices=soup.find_all('tbody',class_="jtwzx2X_taF9Fr1cu6Vk")
    date=soup.find_all('tbody',class_='jtwzx2X_taF9Fr1cu6Vk')
    for t,d,p in zip(titles,date,prices):
        facilities.append(t.text.strip())
        final_date=d.find('td',class_='eAeEgAzoQt7uJJ0H4Mom atz5tYnaqoJ2uRM7nl_f')
        final_price=p.find('td',class_='eAeEgAzoQt7uJJ0H4Mom undefined')
        dates.append(final_date.text.strip())
        price.append(final_price.text.strip())
        
file={
    "Description": facilities,
    "Dates: ": dates,
    "Price":price
}
data=pandas.DataFrame(file)
data.to_excel("properties.xlsx",index=False)
print("Done")

    