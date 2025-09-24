import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Iniciando as configurações
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Testando a busca do Produto
def test_busca_produto(driver):
    driver.get("http://localhost:3031/pedidos")
    search_box = driver.find_element(By.ID, "search")
    search_box.send_keys("noteBook")
    search_box.send_keys(Keys.ENTER)
    time.sleep(2)

    resultados = driver.find_elements(By.CLASS_NAME, "item")
    assert any("noteBook" in r.text for r in resultados)

# Cadastro do Pedido
def test_cadastro_pedido(driver):
    driver.get("http://localhost:3031/pedidos/novo")
    driver.find_element(By.ID, "produto").send_keys("mouse gamer")
    driver.find_element(By.ID, "quantidade").send_keys("2")
    driver.find_element(By.ID, "preco").send_keys("200.00")
    driver.find_element(By.ID, "salvar").click()
    time.sleep(2)

    mensagem = driver.find_element(By.CLASS_NAME, "success").text
    assert "Pedido Cadastrado Com Sucesso" in mensagem

# Atualização das informações do Pedido
def test_atualizacao_pedido(driver):
    driver.get("http://localhost:3031/pedidos")
    driver.find_element(By.LINK_TEXT, "editar").click()
    qtd = driver.find_element(By.ID, "quantidade")
    qtd.clear()
    qtd.send_keys("5")
    driver.find_element(By.ID, "salvar").click()
    time.sleep(2)

    mensagem = driver.find_element(By.CLASS_NAME, "success").text
    assert "Pedido Atualizado Com Sucesso" in mensagem

# Teste para excluir Pedido
def test_deletar_pedido(driver):
    driver.get("http://localhost:3031/pedidos")
    driver.find_element(By.LINK_TEXT, "excluir").click()
    driver.switch_to.alert.accept()
    time.sleep(2)

    mensagem = driver.find_element(By.CLASS_NAME, "success").text
    assert "Pedido Excluído com Sucesso" in mensagem