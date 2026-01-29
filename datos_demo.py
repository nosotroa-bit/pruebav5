"""
Módulo de datos DEMO
Genera datos de ejemplo en memoria para demostración en Streamlit Cloud
"""

import pandas as pd
from datetime import datetime, timedelta
import random

def generar_datos_demo():
    """Genera todos los datos de demostración en un diccionario"""
    
    datos_demo = {}
    
    # ============================================================================
    # CRM_CLIENTES.xlsx - Hoja: LEADS
    # ============================================================================
    
    leads_data = {
        'ID': [1, 2, 3, 4, 5, 6, 7],
        'Nombre Comercial': [
            'Bar El Rincón', 
            'Restaurante La Cocina', 
            'Cafetería Central', 
            'Taberna Don José', 
            'Pizzeria Napoli',
            'Sidrería Amalur',
            'Asador Iruña'
        ],
        'CIF': ['B12345678', 'B23456789', 'B34567890', 'B45678901', 'B56789012', 'B67890100', 'B78901200'],
        'Razón Social': ['El Rincón SL', 'La Cocina SL', 'Central Café SL', 'Don José SL', 'Napoli SL', 'Amalur SL', 'Iruña SL'],
        'Tipo Local': ['Bar', 'Restaurante', 'Cafetería', 'Bar', 'Restaurante', 'Sidrería', 'Asador'],
        'Dirección': [
            'Calle Mayor 10', 
            'Avenida Navarra 25', 
            'Plaza del Castillo 5', 
            'Calle San Nicolás 8', 
            'Calle Estafeta 12',
            'Calle Mercaderes 3',
            'Avenida Bayona 15'
        ],
        'Ciudad': ['Pamplona', 'Pamplona', 'Pamplona', 'Pamplona', 'Pamplona', 'Pamplona', 'Pamplona'],
        'CP': ['31001', '31002', '31001', '31001', '31001', '31001', '31002'],
        'Teléfono': [
            '+34 948 111 111', 
            '+34 948 222 222', 
            '+34 948 333 333', 
            '+34 948 444 444', 
            '+34 948 555 555',
            '+34 948 666 666',
            '+34 948 777 777'
        ],
        'Email': [
            'info@elrincon.com', 
            'contacto@lacocina.es', 
            'hola@central.com', 
            'info@donjose.es', 
            'pizza@napoli.com',
            'sidreria@amalur.com',
            'asador@iruna.com'
        ],
        'Nombre Contacto': ['Juan García', 'María López', 'Pedro Sánchez', 'José Martínez', 'Antonio Ruiz', 'Ander Goikoetxea', 'Amaia Zubieta'],
        'Estado Lead': ['Prospecto', 'Contactado', 'Diagnóstico', 'Propuesta Enviada', 'Cliente', 'Contactado', 'Prospecto'],
        'Origen': ['Google', 'Referido', 'LinkedIn', 'Directo', 'Google', 'Referido', 'LinkedIn'],
        'Fecha Primer Contacto': [
            '2026-01-15', 
            '2026-01-18', 
            '2026-01-20', 
            '2026-01-22', 
            '2026-01-25',
            '2026-01-26',
            '2026-01-28'
        ],
        'Prioridad': ['Alta', 'Media', 'Alta', 'Baja', 'Alta', 'Media', 'Alta'],
        'Comercial Asignado': ['Fernando', 'Fernando', 'Fernando', 'Fernando', 'Fernando', 'Fernando', 'Fernando'],
        'Próxima Acción': [
            'Llamar para agendar visita', 
            'Enviar propuesta económica', 
            'Visita diagnóstico', 
            'Seguimiento propuesta', 
            '',
            'Primera visita presencial',
            'Llamada de presentación'
        ],
        'Fecha Próxima Acción': ['2026-01-30', '2026-01-31', '2026-02-01', '2026-02-03', '', '2026-02-02', '2026-01-31'],
        'Notas': [
            'Interesado en reducir costes de proveedores', 
            'Quiere análisis completo de carta', 
            'Nuevo en el sector, necesita apoyo', 
            'Dudas sobre el precio mensual', 
            'Ya firmó contrato - Cliente activo',
            'Referido por Pizzeria Napoli',
            'Busca mejorar presencia en Google'
        ]
    }
    datos_demo['CRM_CLIENTES.xlsx__LEADS'] = pd.DataFrame(leads_data)
    
    # ============================================================================
    # CRM_CLIENTES.xlsx - Hoja: CLIENTES_ACTIVOS
    # ============================================================================
    
    clientes_data = {
        'ID': [101, 102, 103, 104],
        'Nombre Comercial': ['Pizzeria Napoli', 'Restaurante El Sarao', 'Bar Txoko', 'Mesón Vasco'],
        'CIF': ['B56789012', 'B67890123', 'B78901234', 'B89012345'],
        'Razón Social': ['Napoli SL', 'El Sarao SL', 'Txoko SL', 'Mesón Vasco SL'],
        'Tipo Local': ['Restaurante', 'Restaurante', 'Bar', 'Restaurante'],
        'Dirección': ['Calle Estafeta 12', 'Calle Mercaderes 3', 'Calle Navarrería 7', 'Plaza de Toros 2'],
        'Ciudad': ['Pamplona', 'Pamplona', 'Pamplona', 'Pamplona'],
        'CP': ['31001', '31001', '31001', '31001'],
        'Teléfono': ['+34 948 555 555', '+34 948 666 666', '+34 948 777 777', '+34 948 888 888'],
        'Email': ['pizza@napoli.com', 'info@elsarao.com', 'contacto@txoko.com', 'info@mesonvasco.com'],
        'Nombre Contacto': ['Antonio Ruiz', 'Carmen Díaz', 'Mikel Etxeberria', 'Jon Iriarte'],
        'Fecha Inicio': ['2026-01-25', '2025-12-10', '2025-11-05', '2025-10-15'],
        'Servicio Contratado': ['Cuota Mensual', 'Premium', 'Básico', 'Cuota Mensual'],
        'Precio Mensual': [350.0, 600.0, 250.0, 400.0],
        'Estado': ['Activo', 'Activo', 'Pausado', 'Activo'],
        'MRR': [350.0, 600.0, 0.0, 400.0],
        'Satisfacción (1-5)': [5, 4, 3, 5],
        'Notas': [
            'Cliente muy satisfecho, posible ampliación de servicios',
            'Solicita reunión trimestral de seguimiento',
            'Pausado temporalmente por reformas hasta marzo',
            'Cliente referente, posible caso de éxito'
        ]
    }
    datos_demo['CRM_CLIENTES.xlsx__CLIENTES_ACTIVOS'] = pd.DataFrame(clientes_data)
    
    # ============================================================================
    # CRM_CLIENTES.xlsx - Hoja: INTERACCIONES
    # ============================================================================
    
    interacciones_data = {
        'ID Interacción': [1, 2, 3, 4, 5, 6],
        'Fecha': ['2026-01-26', '2026-01-27', '2026-01-27', '2026-01-28', '2026-01-28', '2026-01-29'],
        'ID Cliente': [101, 102, 101, 103, 102, 104],
        'Nombre Cliente': ['Pizzeria Napoli', 'Restaurante El Sarao', 'Pizzeria Napoli', 'Bar Txoko', 'Restaurante El Sarao', 'Mesón Vasco'],
        'Tipo Interacción': ['Visita', 'Llamada', 'Email', 'Visita', 'Reunión', 'Llamada'],
        'Asunto': [
            'Revisión mensual de escandallos',
            'Consulta sobre nuevo proveedor',
            'Envío informe mensual',
            'Confirmación pausa temporal',
            'Reunión trimestral',
            'Seguimiento satisfacción'
        ],
        'Descripción': [
            'Revisamos los escandallos actualizados. Todo correcto.',
            'Consulta sobre alternativa de proveedor de carne.',
            'Enviado informe mensual con métricas de enero.',
            'Cliente confirma pausa por reformas hasta marzo.',
            'Reunión trimestral de resultados. Muy satisfechos.',
            'Cliente muy contento con el servicio. Posible ampliación.'
        ],
        'Resultado': ['Exitosa', 'Información proporcionada', 'Completada', 'Anotado', 'Exitosa', 'Exitosa'],
        'Responsable': ['Fernando', 'Fernando', 'Fernando', 'Fernando', 'Fernando', 'Fernando'],
        'Próxima Acción': ['', 'Enviar comparativa proveedores', '', '', 'Reunión junio', 'Preparar propuesta ampliación'],
        'Fecha Próxima Acción': ['', '2026-02-05', '', '', '2026-06-15', '2026-02-10']
    }
    datos_demo['CRM_CLIENTES.xlsx__INTERACCIONES'] = pd.DataFrame(interacciones_data)
    
    # ============================================================================
    # CRM_CLIENTES.xlsx - Hoja: SERVICIOS
    # ============================================================================
    
    servicios_data = {
        'ID Servicio': [1, 2, 3, 4, 5],
        'ID Cliente': [101, 102, 103, 104, 101],
        'Nombre Cliente': ['Pizzeria Napoli', 'Restaurante El Sarao', 'Bar Txoko', 'Mesón Vasco', 'Pizzeria Napoli'],
        'Fecha Solicitud': ['2026-01-25', '2025-12-10', '2025-11-05', '2025-10-15', '2026-01-26'],
        'Tipo Servicio': ['Escandallos', 'Auditoría Completa', 'Marketing Digital', 'Escandallos', 'Seguimiento Mensual'],
        'Estado': ['Completado', 'En curso', 'Completado', 'Completado', 'En curso'],
        'Fecha Entrega': ['2026-01-28', '', '2025-12-01', '2025-11-15', ''],
        'Precio': [350.0, 600.0, 250.0, 400.0, 350.0],
        'Notas': [
            'Análisis inicial completado',
            'Auditoría trimestral en proceso',
            'GMB optimizado, redes sociales gestionadas',
            'Carta analizada y optimizada',
            'Seguimiento mensual estándar'
        ]
    }
    datos_demo['CRM_CLIENTES.xlsx__SERVICIOS'] = pd.DataFrame(servicios_data)
    
    # ============================================================================
    # OPERACIONES_ESCANDALLOS.xlsx - Hoja: INGREDIENTES_MAESTRO
    # ============================================================================
    
    ingredientes_maestro_data = {
        'ID Ingrediente': list(range(1, 21)),
        'Nombre': [
            'Aceite de Oliva Virgen Extra',
            'Tomate Triturado',
            'Queso Mozzarella',
            'Harina de Trigo',
            'Ternera (Lomo)',
            'Pollo (Pechuga)',
            'Patatas',
            'Cebolla',
            'Ajo',
            'Sal',
            'Pimienta Negra',
            'Huevos',
            'Leche',
            'Nata para Cocinar',
            'Vino Tinto',
            'Cerveza',
            'Pan',
            'Lechuga',
            'Jamón Serrano',
            'Queso Manchego'
        ],
        'Categoría': [
            'Aceites',
            'Verduras',
            'Lácteos',
            'Harinas',
            'Carnes',
            'Carnes',
            'Verduras',
            'Verduras',
            'Verduras',
            'Condimentos',
            'Condimentos',
            'Lácteos',
            'Lácteos',
            'Lácteos',
            'Bebidas',
            'Bebidas',
            'Pan',
            'Verduras',
            'Embutidos',
            'Lácteos'
        ],
        'Unidad': [
            'Litro',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'KG',
            'Unidad',
            'Litro',
            'Litro',
            'Litro',
            'Litro',
            'Unidad',
            'KG',
            'KG',
            'KG'
        ],
        'Precio Mercado Referencia': [
            5.80,
            1.20,
            8.50,
            0.80,
            18.00,
            4.50,
            0.70,
            0.90,
            3.50,
            0.60,
            8.00,
            0.25,
            0.90,
            2.80,
            4.50,
            1.20,
            0.80,
            1.50,
            22.00,
            15.00
        ]
    }
    datos_demo['OPERACIONES_ESCANDALLOS.xlsx__INGREDIENTES_MAESTRO'] = pd.DataFrame(ingredientes_maestro_data)
    
    # ============================================================================
    # OPERACIONES_ESCANDALLOS.xlsx - Hoja: PRECIOS_POR_CLIENTE
    # ============================================================================
    
    precios_cliente_data = {
        'ID Precio': list(range(1, 16)),
        'ID Cliente': [101, 101, 101, 101, 101, 102, 102, 102, 102, 103, 103, 103, 104, 104, 104],
        'Nombre Cliente': [
            'Pizzeria Napoli', 'Pizzeria Napoli', 'Pizzeria Napoli', 'Pizzeria Napoli', 'Pizzeria Napoli',
            'Restaurante El Sarao', 'Restaurante El Sarao', 'Restaurante El Sarao', 'Restaurante El Sarao',
            'Bar Txoko', 'Bar Txoko', 'Bar Txoko',
            'Mesón Vasco', 'Mesón Vasco', 'Mesón Vasco'
        ],
        'ID Ingrediente': [1, 2, 3, 4, 6, 1, 5, 8, 14, 1, 6, 7, 1, 5, 19],
        'Nombre Ingrediente': [
            'Aceite de Oliva Virgen Extra', 'Tomate Triturado', 'Queso Mozzarella', 'Harina de Trigo', 'Pollo (Pechuga)',
            'Aceite de Oliva Virgen Extra', 'Ternera (Lomo)', 'Cebolla', 'Nata para Cocinar',
            'Aceite de Oliva Virgen Extra', 'Pollo (Pechuga)', 'Patatas',
            'Aceite de Oliva Virgen Extra', 'Ternera (Lomo)', 'Jamón Serrano'
        ],
        'Precio Cliente': [5.50, 1.15, 8.20, 0.75, 4.30, 6.00, 19.00, 0.85, 2.90, 5.80, 4.60, 0.68, 5.60, 17.50, 21.00],
        'Unidad': [
            'Litro', 'KG', 'KG', 'KG', 'KG',
            'Litro', 'KG', 'KG', 'Litro',
            'Litro', 'KG', 'KG',
            'Litro', 'KG', 'KG'
        ],
        'Precio Mercado Referencia': [5.80, 1.20, 8.50, 0.80, 4.50, 5.80, 18.00, 0.90, 2.80, 5.80, 4.50, 0.70, 5.80, 18.00, 22.00],
        'Desviación %': [-5.2, -4.2, -3.5, -6.3, -4.4, 3.4, 5.6, -5.6, 3.6, 0.0, 2.2, -2.9, -3.4, -2.8, -4.5],
        'Última Actualización': [
            '2026-01-25', '2026-01-25', '2026-01-25', '2026-01-25', '2026-01-25',
            '2025-12-10', '2025-12-10', '2025-12-10', '2025-12-10',
            '2025-11-05', '2025-11-05', '2025-11-05',
            '2025-10-15', '2025-10-15', '2025-10-15'
        ],
        'Proveedor': [
            'Distribuidora Navarra', 'Distribuidora Navarra', 'Lácteos del Norte', 'Harinas García', 'Avícola San Jorge',
            'Aceites Premium', 'Carnicería Central', 'Verduras Frescas SL', 'Lácteos del Norte',
            'Distribuidora Navarra', 'Avícola San Jorge', 'Verduras Frescas SL',
            'Distribuidora Navarra', 'Carnicería Iruña', 'Embutidos Artesanos'
        ],
        'Notas': ['Buen precio', 'Precio competitivo', 'Calidad premium', 'Económico', 'Buen proveedor',
                  'Revisar', 'Algo caro', 'Buen precio', 'Aceptable',
                  'Precio mercado', 'Aceptable', 'Muy buen precio',
                  'Buen precio', 'Excelente calidad', 'Artesano']
    }
    datos_demo['OPERACIONES_ESCANDALLOS.xlsx__PRECIOS_POR_CLIENTE'] = pd.DataFrame(precios_cliente_data)
    
    # ============================================================================
    # OPERACIONES_ESCANDALLOS.xlsx - Hoja: CARTA_CLIENTES
    # ============================================================================
    
    carta_data = {
        'ID Plato': list(range(1, 13)),
        'ID Cliente': [101, 101, 101, 102, 102, 102, 103, 103, 104, 104, 104, 104],
        'Nombre Cliente': [
            'Pizzeria Napoli', 'Pizzeria Napoli', 'Pizzeria Napoli',
            'Restaurante El Sarao', 'Restaurante El Sarao', 'Restaurante El Sarao',
            'Bar Txoko', 'Bar Txoko',
            'Mesón Vasco', 'Mesón Vasco', 'Mesón Vasco', 'Mesón Vasco'
        ],
        'Nombre Plato': [
            'Pizza Margarita', 'Pizza Napolitana', 'Calzone Especial',
            'Chuletón de Ternera', 'Merluza en Salsa Verde', 'Ensalada Mixta',
            'Pintxo de Pollo', 'Patatas Bravas',
            'Chuletón al Horno', 'Pimientos Rellenos', 'Ensalada Templada', 'Tarta de Queso'
        ],
        'Categoría': [
            'Pizza', 'Pizza', 'Pizza',
            'Carne', 'Pescado', 'Ensalada',
            'Pintxo', 'Tapa',
            'Carne', 'Verdura', 'Ensalada', 'Postre'
        ],
        'Precio Venta': [12.00, 14.00, 13.50, 28.00, 18.00, 8.50, 3.50, 6.00, 32.00, 12.00, 9.50, 6.00],
        'Coste Total': [4.20, 5.10, 5.80, 12.50, 7.20, 2.80, 1.40, 1.80, 14.00, 4.50, 3.20, 2.10],
        'Margen €': [7.80, 8.90, 7.70, 15.50, 10.80, 5.70, 2.10, 4.20, 18.00, 7.50, 6.30, 3.90],
        'Margen %': [65.0, 63.6, 57.0, 55.4, 60.0, 67.1, 60.0, 70.0, 56.3, 62.5, 66.3, 65.0],
        'Food Cost %': [35.0, 36.4, 43.0, 44.6, 40.0, 32.9, 40.0, 30.0, 43.8, 37.5, 33.7, 35.0],
        'Popularidad': ['Alta', 'Media', 'Baja', 'Alta', 'Media', 'Alta', 'Alta', 'Media', 'Alta', 'Media', 'Baja', 'Alta']
    }
    datos_demo['OPERACIONES_ESCANDALLOS.xlsx__CARTA_CLIENTES'] = pd.DataFrame(carta_data)
    
    # ============================================================================
    # OPERACIONES_ESCANDALLOS.xlsx - Hoja: ESCANDALLOS
    # ============================================================================
    
    escandallos_data = {
        'ID Escandallo': list(range(1, 21)),
        'ID Plato': [1, 1, 1, 1, 2, 2, 2, 2, 2, 4, 4, 4, 7, 7, 9, 9, 9, 10, 10, 11],
        'ID Cliente': [101, 101, 101, 101, 101, 101, 101, 101, 101, 102, 102, 102, 103, 103, 104, 104, 104, 104, 104, 104],
        'Nombre Plato': [
            'Pizza Margarita', 'Pizza Margarita', 'Pizza Margarita', 'Pizza Margarita',
            'Pizza Napolitana', 'Pizza Napolitana', 'Pizza Napolitana', 'Pizza Napolitana', 'Pizza Napolitana',
            'Chuletón de Ternera', 'Chuletón de Ternera', 'Chuletón de Ternera',
            'Pintxo de Pollo', 'Pintxo de Pollo',
            'Chuletón al Horno', 'Chuletón al Horno', 'Chuletón al Horno',
            'Pimientos Rellenos', 'Pimientos Rellenos',
            'Ensalada Templada'
        ],
        'ID Ingrediente': [1, 2, 3, 4, 1, 2, 3, 4, 19, 1, 5, 8, 1, 6, 1, 5, 19, 1, 8, 1],
        'Nombre Ingrediente': [
            'Aceite de Oliva Virgen Extra', 'Tomate Triturado', 'Queso Mozzarella', 'Harina de Trigo',
            'Aceite de Oliva Virgen Extra', 'Tomate Triturado', 'Queso Mozzarella', 'Harina de Trigo', 'Jamón Serrano',
            'Aceite de Oliva Virgen Extra', 'Ternera (Lomo)', 'Cebolla',
            'Aceite de Oliva Virgen Extra', 'Pollo (Pechuga)',
            'Aceite de Oliva Virgen Extra', 'Ternera (Lomo)', 'Jamón Serrano',
            'Aceite de Oliva Virgen Extra', 'Cebolla',
            'Aceite de Oliva Virgen Extra'
        ],
        'Cantidad': [0.02, 0.15, 0.12, 0.25, 0.02, 0.15, 0.15, 0.25, 0.05, 0.01, 0.50, 0.05, 0.005, 0.15, 0.01, 0.60, 0.03, 0.01, 0.10, 0.01],
        'Unidad': [
            'Litro', 'KG', 'KG', 'KG',
            'Litro', 'KG', 'KG', 'KG', 'KG',
            'Litro', 'KG', 'KG',
            'Litro', 'KG',
            'Litro', 'KG', 'KG',
            'Litro', 'KG',
            'Litro'
        ],
        'Precio Unitario': [5.50, 1.15, 8.20, 0.75, 5.50, 1.15, 8.20, 0.75, 21.00, 6.00, 19.00, 0.85, 5.80, 4.60, 5.60, 17.50, 21.00, 5.60, 0.85, 5.60],
        'Coste Ingrediente': [0.11, 0.17, 0.98, 0.19, 0.11, 0.17, 1.23, 0.19, 1.05, 0.06, 9.50, 0.04, 0.03, 0.69, 0.06, 10.50, 0.63, 0.06, 0.09, 0.06]
    }
    datos_demo['OPERACIONES_ESCANDALLOS.xlsx__ESCANDALLOS'] = pd.DataFrame(escandallos_data)
    
    # ============================================================================
    # OPERACIONES_ESCANDALLOS.xlsx - Hoja: COMPRAS_CLIENTE
    # ============================================================================
    
    compras_data = {
        'ID Compra': list(range(1, 11)),
        'ID Cliente': [101, 101, 102, 102, 103, 103, 104, 104, 101, 102],
        'Nombre Cliente': [
            'Pizzeria Napoli', 'Pizzeria Napoli',
            'Restaurante El Sarao', 'Restaurante El Sarao',
            'Bar Txoko', 'Bar Txoko',
            'Mesón Vasco', 'Mesón Vasco',
            'Pizzeria Napoli',
            'Restaurante El Sarao'
        ],
        'Fecha Compra': [
            '2026-01-20', '2026-01-22',
            '2026-01-18', '2026-01-25',
            '2026-01-15', '2026-01-20',
            '2026-01-17', '2026-01-24',
            '2026-01-28',
            '2026-01-28'
        ],
        'Proveedor': [
            'Distribuidora Navarra', 'Lácteos del Norte',
            'Carnicería Central', 'Verduras Frescas SL',
            'Distribuidora Navarra', 'Avícola San Jorge',
            'Carnicería Iruña', 'Embutidos Artesanos',
            'Distribuidora Navarra',
            'Aceites Premium'
        ],
        'ID Ingrediente': [1, 3, 5, 8, 1, 6, 5, 19, 2, 14],
        'Nombre Ingrediente': [
            'Aceite de Oliva Virgen Extra', 'Queso Mozzarella',
            'Ternera (Lomo)', 'Cebolla',
            'Aceite de Oliva Virgen Extra', 'Pollo (Pechuga)',
            'Ternera (Lomo)', 'Jamón Serrano',
            'Tomate Triturado',
            'Nata para Cocinar'
        ],
        'Cantidad Comprada': [5.0, 10.0, 15.0, 20.0, 5.0, 12.0, 20.0, 5.0, 25.0, 10.0],
        'Precio Unitario': [5.50, 8.20, 19.00, 0.85, 5.80, 4.60, 17.50, 21.00, 1.15, 2.90],
        'Total': [27.50, 82.00, 285.00, 17.00, 29.00, 55.20, 350.00, 105.00, 28.75, 29.00],
        'Nº Factura': ['F001', 'F002', 'F003', 'F004', 'F005', 'F006', 'F007', 'F008', 'F009', 'F010']
    }
    datos_demo['OPERACIONES_ESCANDALLOS.xlsx__COMPRAS_CLIENTE'] = pd.DataFrame(compras_data)
    
    # ============================================================================
    # Crear DataFrames vacíos para otras hojas que no se usan en DEMO
    # ============================================================================
    
    # KPIS_MENSUALES (vacío por ahora)
    datos_demo['EMPRESA.xlsx__KPIS_MENSUALES'] = pd.DataFrame()
    
    # PROVEEDORES (vacío)
    datos_demo['PROVEEDORES.xlsx__PROVEEDORES'] = pd.DataFrame()
    
    return datos_demo
