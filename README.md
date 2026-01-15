# PDF to PNG Converter

Um conversor simples e eficiente de PDF para PNG com interface gráfica (GUI), desenvolvido em Python.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.x-blue.svg)

## Funcionalidades

- **Interface Gráfica Simples**: Fácil de usar, construída com Tkinter (nativo do Python).
- **Seleção de Origem e Destino**: Escolha o arquivo PDF e a pasta onde as imagens serão salvas.
- **Alta Qualidade**: Permite definir o DPI (Dots Per Inch) para a conversão. O padrão é **300 DPI** (qualidade de impressão), garantindo imagens muito mais nítidas que a extração padrão.
- **Conversão em Massa**: Converte todas as páginas do PDF automaticamente.

## Pré-requisitos

Você precisa ter o Python instalado. O projeto utiliza a biblioteca `PyMuPDF` (módulo `fitz`) para renderização dos PDFs.

## Instalação

1. Clone este repositório ou baixe os arquivos.
2. Instale as dependências usando o pip:

```bash
pip install pymupdf
```

## Como Usar

Execute o script `pdf_to_png.py`:

```bash
python pdf_to_png.py
```

1. Clique em **Browse** para selecionar seu arquivo PDF.
2. (Opcional) Selecione uma pasta de destino. Se deixar em branco, as imagens serão salvas na mesma pasta do PDF.
3. Ajuste o **DPI / Qualidade** se desejar (300 é o recomendado).
4. Clique em **CONVERTER PARA PNG**.

## Tecnologias Utilizadas

- **Python 3**
- **Tkinter**: Para a interface gráfica.
- **PyMuPDF**: Para processamento e renderização de PDFs.

## Autor

Desenvolvido para automatizar a conversão de documentos com facilidade.
