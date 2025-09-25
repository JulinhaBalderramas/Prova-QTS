import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
 
URL="C:\\Users\\Aluno\\Downloads\\ExProva_Selenium-master\\index.html"
 
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    yield driver
    driver.quit()
 
#teste para verificar as funcionalidades, resultado correto 
def test_envio_valido(driver):
 
    driver.find_element(By.ID, "nome").send_keys("Julia Bincoleto")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("ju_email")
    time.sleep(1)
    driver.find_element(By.ID, "mensagem").send_keys("O design do site poderia ser verde")
    time.sleep(1)

    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(1)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    assert select.first_selected_option.text== "Dúvidas"
 
    select.select_by_visible_text("Sugestões")
    time.sleep(1)
    assert select.first_selected_option.text == "Sugestões"

    driver.find_element(By.ID, "btn-envio").click()
    time.sleep(1)
    
    message= driver.find_element(By.ID, "mensagem-clique").text
    assert message ==  "Informações enviadas com sucesso!"

#teste para verificar se quando não preenchemos as informações ele falha, resultado falho 
def test_envio_falho (driver):
    driver.find_element(By.ID, "nome").send_keys("Joaozinho")
    time.sleep(1)

    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(1)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    assert select.first_selected_option.text== "Dúvidas"

    driver.find_element(By.ID, "mensagem").send_keys("preciso de ajuda para acessar")
    time.sleep(1)






