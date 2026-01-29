"""
UTILS_DEMO.PY - Versión DEMO para Streamlit Cloud
Trabaja con datos en memoria en lugar de archivos Excel
"""

import pandas as pd
import streamlit as st
from datetime import datetime, date
import os

# Variable global para almacenar datos en memoria
_DATOS_DEMO = None

def inicializar_demo():
    """Inicializa los datos demo en memoria la primera vez"""
    global _DATOS_DEMO
    if _DATOS_DEMO is None:
        import datos_demo
        _DATOS_DEMO = datos_demo.generar_datos_demo()
        print("✅ MODO DEMO: Datos generados en memoria")
    return _DATOS_DEMO

def es_modo_demo():
    """Detecta si estamos en modo DEMO (sin archivos Excel)"""
    # Si no existe la carpeta datos, estamos en modo DEMO
    return not os.path.exists('datos')

# ============================================================================
# FUNCIONES DE LECTURA (adaptadas para DEMO)
# ============================================================================

def leer_excel(archivo, hoja):
    """
    Lee datos - Version DEMO usa memoria, version normal usa Excel
    """
    if es_modo_demo():
        # MODO DEMO: Leer desde memoria
        datos = inicializar_demo()
        clave = f"{os.path.basename(archivo)}__{hoja}"
        
        if clave in datos:
            return datos[clave].copy()  # .copy() para evitar modificaciones accidentales
        else:
            print(f"⚠️ DEMO: Hoja no encontrada: {clave}")
            return pd.DataFrame()
    else:
        # MODO NORMAL: Leer desde Excel
        try:
            df = pd.read_excel(archivo, sheet_name=hoja)
            return df
        except Exception as e:
            st.error(f"Error al leer {archivo} - {hoja}: {str(e)}")
            return pd.DataFrame()

def leer_todas_hojas(archivo):
    """Lee todas las hojas de un archivo"""
    if es_modo_demo():
        datos = inicializar_demo()
        nombre_archivo = os.path.basename(archivo)
        hojas = {}
        
        for clave in datos.keys():
            if clave.startswith(nombre_archivo + "__"):
                nombre_hoja = clave.split("__")[1]
                hojas[nombre_hoja] = datos[clave].copy()
        
        return hojas
    else:
        try:
            excel_file = pd.ExcelFile(archivo)
            hojas = {}
            for nombre_hoja in excel_file.sheet_names:
                hojas[nombre_hoja] = pd.read_excel(archivo, sheet_name=nombre_hoja)
            return hojas
        except Exception as e:
            st.error(f"Error al leer {archivo}: {str(e)}")
            return {}

# ============================================================================
# FUNCIONES DE ESCRITURA (adaptadas para DEMO)
# ============================================================================

def escribir_excel(archivo, hoja, df):
    """
    Escribe datos - Version DEMO solo actualiza memoria (no persiste)
    """
    if es_modo_demo():
        # MODO DEMO: Actualizar en memoria (no persiste entre sesiones)
        datos = inicializar_demo()
        clave = f"{os.path.basename(archivo)}__{hoja}"
        _DATOS_DEMO[clave] = df.copy()
        
        st.warning("⚠️ MODO DEMO: Los cambios NO se guardan entre sesiones")
        print(f"[DEMO] Actualizado en memoria: {clave} con {len(df)} filas")
        return True
    else:
        # MODO NORMAL: Escribir en Excel
        try:
            excel_file = pd.ExcelFile(archivo)
            hojas_existentes = {}
            
            for nombre_hoja in excel_file.sheet_names:
                if nombre_hoja == hoja:
                    hojas_existentes[nombre_hoja] = df
                else:
                    hojas_existentes[nombre_hoja] = pd.read_excel(archivo, sheet_name=nombre_hoja)
            
            if hoja not in hojas_existentes:
                hojas_existentes[hoja] = df
            
            with pd.ExcelWriter(archivo, engine='openpyxl', mode='w') as writer:
                for nombre_hoja, datos in hojas_existentes.items():
                    datos.to_excel(writer, sheet_name=nombre_hoja, index=False)
            
            print(f"✅ Excel guardado: {hoja} con {len(df)} filas")
            return True
            
        except PermissionError as e:
            st.error(f"❌ El archivo está bloqueado.")
            return False
            
        except Exception as e:
            st.error(f"Error al escribir en {archivo}: {str(e)}")
            return False

def agregar_fila(archivo, hoja, nueva_fila):
    """Agrega una nueva fila"""
    try:
        df = leer_excel(archivo, hoja)
        nuevo_df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
        return escribir_excel(archivo, hoja, nuevo_df)
    except Exception as e:
        st.error(f"Error al agregar fila: {str(e)}")
        return False

def actualizar_fila(archivo, hoja, indice, columna, nuevo_valor):
    """Actualiza un valor específico"""
    try:
        df = leer_excel(archivo, hoja)
        df.loc[df.iloc[:, 0] == indice, columna] = nuevo_valor
        return escribir_excel(archivo, hoja, df)
    except Exception as e:
        st.error(f"Error al actualizar: {str(e)}")
        return False

def eliminar_fila(archivo, hoja, indice):
    """Elimina una fila"""
    try:
        df = leer_excel(archivo, hoja)
        df = df[df.iloc[:, 0] != indice]
        return escribir_excel(archivo, hoja, df)
    except Exception as e:
        st.error(f"Error al eliminar: {str(e)}")
        return False

# ============================================================================
# RESTO DE FUNCIONES (sin cambios)
# ============================================================================

def formatear_moneda(valor):
    """Formatea un número como moneda"""
    try:
        return f"{float(valor):,.2f} €"
    except:
        return "0,00 €"

def formatear_porcentaje(valor):
    """Formatea un número como porcentaje"""
    try:
        return f"{float(valor):.1f}%"
    except:
        return "0.0%"

def color_margen(margen):
    """Devuelve color según el margen"""
    try:
        margen = float(margen)
        if margen < 20:
            return 'red'
        elif margen < 30:
            return 'orange'
        else:
            return 'green'
    except:
        return 'black'

def obtener_siguiente_id(archivo, hoja):
    """Obtiene el siguiente ID disponible"""
    try:
        df = leer_excel(archivo, hoja)
        if df.empty:
            return 1
        max_id = df.iloc[:, 0].max()
        return int(max_id) + 1 if pd.notna(max_id) else 1
    except:
        return 1

def validar_email(email):
    """Valida formato de email"""
    import re
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email) is not None

def validar_telefono(telefono):
    """Valida formato de teléfono español"""
    import re
    patron = r'^[6-9]\d{8}$'
    telefono_limpio = ''.join(filter(str.isdigit, str(telefono)))
    return re.match(patron, telefono_limpio) is not None

def validar_cif(cif):
    """Valida formato de CIF español (básico)"""
    import re
    patron = r'^[A-Z]\d{8}$'
    return re.match(patron, str(cif).upper()) is not None

def fecha_a_texto(fecha):
    """Convierte fecha a texto legible"""
    if pd.isna(fecha):
        return ""
    try:
        if isinstance(fecha, str):
            return fecha
        return fecha.strftime("%d/%m/%Y")
    except:
        return ""

def texto_a_fecha(texto):
    """Convierte texto a fecha"""
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except:
        return None
