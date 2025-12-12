Meteor Radar Wind Analysis

Zonal and Meridional Wind Components

Este repositório contém um script para leitura, organização e visualização de dados de vento derivados de um Radar Meteor SKiYMET, equipamento amplamente utilizado para medir os componentes zonal (U) e meridional (V) dos ventos na região mesossférica - (dados já previamante tratados)

Os arquivos de entrada consistem em dados previamente processados, organizados em múltiplas alturas típicas desse sistema (81–99 km), contendo séries temporais horárias ou sub-horárias dos componentes do vento e variáveis associadas.

Funcionalidades principais

Leitura de arquivos tabulados com estrutura típica do SKiYMET (metadados iniciais + colunas por altitude).

Conversão da coluna temporal para formato datetime.

Extração dos componentes zonal e meridional.

Cálculo de estatísticas básicas.

Plot de uma série temporal para inspeção dos perfis de vento.

Arquivos

wind_plot.py – Script principal de processamento e visualização.
