LOGADO = 'a[href="/logout"]'

FILTRO_MODELO = "#buscar_model"
FILTRO_SOFTWARE = "#buscar_sw_version"
FILTRO_STATUS = "#buscar_online"
LINHAS_LISTA = "tbody tr"
LINK_EQUIPAMENTO = 'a[href^="/tr-069/device/"][href$="/info"]'
COLUNA_MODELO = 2
COLUNA_SOFTWARE = 4
COLUNA_STATUS = 10

# Elemento que abre o modal de firmware. Na interface atual é um rótulo direto
# (a.ui.label "Atualizar Firmware"); na antiga era um item dentro do menu Ações.
ABRIR_FIRMWARE = """[onclick*="acs_firmware_update_modal"]"""
# Interface antiga: a página tinha dois .acs_menu; o de Ações contém a opção de firmware.
MENU_ACOES = f".acs_menu:has({ABRIR_FIRMWARE})"

MODAL_FIRMWARE = "#acs_firmware_update_modal"
SELETOR_FIRMWARE = "#acs_firmware_update_modal .ui.dropdown"
BOTAO_ATUALIZAR = "#btn_ok_firmware_update"
BOTAO_CANCELAR = "#acs_firmware_update_modal .actions .deny"

MENSAGEM = ".ui.toast"


def proxima_pagina(numero_atual: int) -> str:
    return f'.busca-pag a[href="?page={numero_atual + 1}"]'


def item_firmware(firmware_id: str) -> str:
    return f'{SELETOR_FIRMWARE} .item[data-value="{firmware_id}"]'
