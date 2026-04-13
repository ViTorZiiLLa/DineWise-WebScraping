import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
import random


def abrir_navegador():
    driver = webdriver.Chrome()
    driver.get("https://dinewise-staging.azurewebsites.net/insumo")
    salvar_insumo(driver)
    #testar_excluir(driver)

def salvar_insumo(driver):
    try:
        botao_adicionar = driver.find_element(By.XPATH, "/html/body/div/main/div/button")
        botao_adicionar.click()
        time.sleep(5)

        botao_nome = driver.find_element(By.XPATH, """//*[@id="input-nome"]""")
        botao_nome.send_keys("Arroz")
        time.sleep(2)

        botao_preco = driver.find_element(By.XPATH, """//*[@id="input-preco"]""")
        botao_preco.send_keys("5,5")
        time.sleep(2)

        numero_sorteado = random.randint(1,4)
        select_unidades = driver.find_element(By.NAME, "unidadeMedida")
        select = Select(select_unidades)
        select.select_by_index(numero_sorteado)
        time.sleep(5)

        botao_salvar = driver.find_element(By.XPATH, """/html/body/div/main/div/dialog/section/form/div[5]/button""")
        botao_salvar.click()
        print("Salvou insumo com sucesso!")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

def testar_excluir(driver):
    numero_sorteado = random.randint(1,10)
    tabela = driver.find_element(By.XPATH, """/html/body/div/main/section/div[2]/table/tbody""")
    linhas = tabela.find_elements(By.TAG_NAME, "tr")
    

    
    botoes = linhas[numero_sorteado].find_elements(By.TAG_NAME, "button")
    botoes[1].click()
    botao_confirmacao = driver.find_element(By.XPATH, """/html/body/dialog/section/div/div/button[1]""")
    botao_confirmacao.click()

abrir_navegador()