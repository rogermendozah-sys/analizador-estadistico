import streamlit as st
import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt
import seaborn as sns
import os
from io import BytesIO
from datetime import datetime

# 1. Configuración de la página
st.set_page_config(page_title="Analizador Pro - Roger Mendoza", layout="wide")

st.title("📊 Analizador Estadístico Descriptivo")
st.write("Sube tu archivo para generar un reporte profesional con gráficas integradas en Excel.")

archivo = st.file_uploader("Cargar dataset (CSV o XLSX)", type=["csv", "xlsx"])

if archivo:
    # 2. Lectura de datos
    df = pd.read_csv(archivo) if archivo.name.endswith('.csv') else pd.read_excel(archivo)
    cols_num = df.select_dtypes(include=['number']).columns.tolist()

    if cols_num:
        col_sel = st.selectbox("Selecciona la columna para analizar:", options=cols_num)
        datos = df[col_sel].dropna().sort_values().reset_index(drop=True)
        
        # 3. Cálculos Estadísticos
        n = len(datos)
        media, mediana, desviacion = datos.mean(), datos.median(), datos.std()
        k = math.ceil(1 + 3.322 * math.log10(n))
        rango = datos.max() - datos.min()
        ancho = rango / k
        
        # 4. Interfaz en Streamlit (Métricas)
        st.divider()
        c1, c2, c3 = st.columns(3)
        c1.metric("Media", f"{media:.2f}")
        c2.metric("Mediana", f"{mediana:.2f}")
        c3.metric("Desviación", f"{desviacion:.2f}")

        # 5. Generación del Gráfico
        st.write("### 📈 Visualización de Distribución")
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.histplot(datos, bins=k, kde=True, color="teal", edgecolor="black", ax=ax)
        ax.axvline(media, color='red', linestyle='--', label=f'Media: {media:.2f}')
        ax.set_title(f"Distribución de {col_sel}")
        ax.legend()
        st.pyplot(fig)

        # 6. Preparación de la imagen para Excel
        nombre_temp_img = "temp_grafica.png"
        plt.savefig(nombre_temp_img, bbox_inches='tight', dpi=100)
        plt.close() # Cerramos la figura para liberar memoria

        # 7. Tabla de Frecuencias
        bins = np.arange(datos.min(), datos.max() + ancho + 0.01, ancho)
        frec_abs, edges = np.histogram(datos, bins=bins)
        
        tabla_frec = pd.DataFrame({
            "Intervalo": [f"[{edges[i]:.2f} - {edges[i+1]:.2f}]" for i in range(len(edges)-1)],
            "Frec. Absoluta": frec_abs,
            "Frec. Relativa": (frec_abs / n).round(4),
            "Porcentaje (%)": ((frec_abs / n) * 100).round(2)
        })

       # --- PROCESO DE GUARDADO PROFESIONAL ---
        output = BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            # 1. Creamos los formatos (Negritas, Colores, Fechas)
            workbook = writer.book
            fmt_firma = workbook.add_format({'font_name': 'Georgia', 'bold': True, 'font_size': 16, 'font_color': '#003366'})
            fmt_fecha = workbook.add_format({'num_format': 'dd/mm/yyyy', 'align': 'left'})

            # Hoja 1: Datos Limpios
            datos.to_frame(name="Datos Ordenados").to_excel(writer, sheet_name='1-Datos Limpios', startrow=4, index=False)
            
            # Hoja 2: Tabla de Frecuencias
            tabla_frec.to_excel(writer, sheet_name='2-Tabla de Frecuencias', startrow=4, index=False)
            
            # Hoja 3: Métricas
            df_met = pd.DataFrame({
                "Métrica": ["Media", "Mediana", "Desviación", "Muestra (n)", "Mínimo", "Máximo"],
                "Valor": [media, mediana, desviacion, n, datos.min(), datos.max()]
            })
            df_met.to_excel(writer, sheet_name='3-Metricas', startrow=4, index=False)
            
            # Hoja 4: Gráficas
            pd.DataFrame().to_excel(writer, sheet_name='4-Graficas', startrow=4)
            worksheet_img = writer.sheets['4-Graficas']
            worksheet_img.insert_image('B6', nombre_temp_img) # La bajamos un poco para que no tape la firma

            # 2. Aplicamos la firma y fecha a TODAS las hojas
            for nombre_hoja, worksheet in writer.sheets.items():
                worksheet.write('A1', 'Roger Mendoza', fmt_firma)
                worksheet.write('A2', 'Reporte Estadístico Automatizado', workbook.add_format({'italic': True}))
                worksheet.write('D1', datetime.now(), fmt_fecha)
                worksheet.set_column('A:E', 20) # Ajustamos el ancho para que se vea bien

        # --- BOTÓN DE DESCARGA ---
        st.divider()
        st.download_button(
            label="📥 Descargar Reporte Final (Con Firma y Gráfico)",
            data=output.getvalue(),
            file_name=f"Reporte_RogerMendoza_{col_sel}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

        # 10. Limpieza (FUERA del bloque with)
        if os.path.exists(nombre_temp_img):
            os.remove(nombre_temp_img)
            
    else:
        st.error("El archivo no contiene columnas numéricas válidas.")