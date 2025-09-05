import tkinter as tk
from tkinter import ttk, messagebox, font
import json
import os
from datetime import datetime

class TienditaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Ventas - Tiendita Mexicana")
        self.root.geometry("1000x700")
        
        # Configurar estilo oscuro
        self.estilo = ttk.Style()
        self.estilo.theme_use('clam')
        
        # Configurar colores
        self.fondo_oscuro = '#1e1e1e'
        self.fondo_widget = '#2d2d2d'
        self.texto_claro = '#ffffff'
        self.acento = '#8a2be2'  # Morado
        self.borde_morado = '#6a0dad'  # Morado más oscuro para bordes
        
        # Configurar estilo general
        self.root.configure(bg=self.fondo_oscuro)
        
        # Configurar estilos de ttk
        self.estilo.configure('.', 
                            background=self.fondo_oscuro,
                            foreground=self.texto_claro,
                            fieldbackground=self.fondo_widget,
                            selectbackground=self.acento,
                            selectforeground=self.texto_claro)
        
        # Estilo para los frames
        self.estilo.configure('TFrame', 
                            background=self.fondo_oscuro,
                            bordercolor=self.borde_morado)
        
        # Estilo para los LabelFrame
        self.estilo.configure('TLabelframe', 
                            background=self.fondo_oscuro,
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
        self.estilo.configure('TLabelframe.Label', 
                            background=self.fondo_oscuro,
                            foreground=self.acento,
                            font=('Arial', 10, 'bold'))
        
        # Estilo para las etiquetas
        self.estilo.configure('TLabel', 
                            background=self.fondo_oscuro,
                            foreground=self.texto_claro)
        
        # Estilo para los botones
        self.estilo.configure('TButton',
                            background=self.fondo_widget,
                            foreground=self.texto_claro,
                            borderwidth=1,
                            relief='raised',
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
                            
        # Estilo para botón de peligro
        self.estilo.configure('Danger.TButton',
                            background='#8b0000',  # Rojo oscuro
                            foreground=self.texto_claro,
                            borderwidth=1,
                            relief='raised',
                            bordercolor='#ff0000',  # Rojo
                            lightcolor='#ff0000',
                            darkcolor='#8b0000')
        self.estilo.map('Danger.TButton',
                      background=[('active', '#ff0000')],
                      foreground=[('active', self.texto_claro)])
        self.estilo.map('TButton',
                       background=[('active', self.acento)],
                       foreground=[('active', self.texto_claro)])
        
        # Estilo para los campos de entrada
        self.estilo.configure('TEntry',
                            fieldbackground=self.fondo_widget,
                            foreground=self.texto_claro,
                            insertcolor=self.texto_claro,
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
        
        # Estilo para los combobox
        self.estilo.configure('TCombobox',
                            fieldbackground=self.fondo_widget,
                            background=self.fondo_widget,
                            foreground=self.texto_claro,
                            arrowcolor=self.texto_claro,
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
        
        # Estilo para el Treeview
        self.estilo.configure('Treeview',
                            background=self.fondo_widget,
                            foreground=self.texto_claro,
                            fieldbackground=self.fondo_widget,
                            borderwidth=1,
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
        self.estilo.map('Treeview',
                       background=[('selected', self.acento)],
                       foreground=[('selected', self.texto_claro)])
        
        # Estilo para los headers del Treeview
        self.estilo.configure('Treeview.Heading',
                            background='#3c3f41',
                            foreground=self.texto_claro,
                            relief='flat',
                            bordercolor=self.borde_morado)
        self.estilo.map('Treeview.Heading',
                       background=[('active', self.acento)])
        
        # Estilo para los Notebook tabs
        self.estilo.configure('TNotebook', 
                            background=self.fondo_oscuro,
                            bordercolor=self.borde_morado)
        self.estilo.configure('TNotebook.Tab',
                            background='#3c3f41',
                            foreground=self.texto_claro,
                            padding=[10, 5],
                            borderwidth=1,
                            bordercolor=self.borde_morado,
                            lightcolor=self.borde_morado,
                            darkcolor=self.borde_morado)
        self.estilo.map('TNotebook.Tab',
                       background=[('selected', self.acento)],
                       foreground=[('selected', self.texto_claro)])
        
        # Inicializar variables
        self.productos = self.cargar_productos()
        self.carrito = []
        self.total_venta = 0.0
        
        self.crear_interfaz()
    
    def cargar_productos(self):
        if os.path.exists('productos.json'):
            with open('productos.json', 'r') as f:
                return json.load(f)
        return []
    
    def guardar_productos(self):
        with open('productos.json', 'w') as f:
            json.dump(self.productos, f, indent=4)
    
    def crear_interfaz(self):
        # Crear pestañas con estilo
        notebook = ttk.Notebook(self.root, style='TNotebook')
        notebook.pack(expand=True, fill='both', padx=10, pady=10)
        
        # Configurar el estilo del notebook para que herede el fondo oscuro
        notebook_style = ttk.Style()
        notebook_style.configure('TNotebook', background=self.fondo_oscuro)
        notebook_style.configure('TNotebook.Tab', background=self.fondo_oscuro, foreground=self.texto_claro)
        
        # Pestaña de Venta
        self.crear_pestana_venta(notebook)
        
        # Pestaña de Inventario
        self.crear_pestana_inventario(notebook)
        
        # Pestaña de Corte de Caja
        self.crear_pestana_corte(notebook)
        
        # Pestaña de Alertas
        self.crear_pestana_alertas(notebook)
    
    def crear_pestana_venta(self, notebook):
        frame_venta = ttk.Frame(notebook, style='TFrame')
        notebook.add(frame_venta, text="Venta")
        
        # Variables
        self.busqueda_var = tk.StringVar()
        self.cantidad_var = tk.StringVar(value="1")
        self.efectivo_var = tk.StringVar()
        self.cambio_var = tk.StringVar()
        
        # Frame de búsqueda
        frame_busqueda = ttk.LabelFrame(frame_venta, text="Buscar Producto", style='TLabelframe')
        frame_busqueda.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(frame_busqueda, text="Código o Nombre:").pack(side='left', padx=5)
        ttk.Entry(frame_busqueda, textvariable=self.busqueda_var).pack(side='left', fill='x', expand=True, padx=5)
        ttk.Button(frame_busqueda, text="Buscar", command=self.buscar_producto).pack(side='left', padx=5)
        
        # Frame de cantidad
        frame_cantidad = ttk.Frame(frame_venta, style='TFrame')
        frame_cantidad.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(frame_cantidad, text="Cantidad:").pack(side='left', padx=5)
        ttk.Spinbox(frame_cantidad, from_=1, to=100, textvariable=self.cantidad_var, width=5).pack(side='left', padx=5)
        ttk.Button(frame_cantidad, text="Agregar al Carrito", command=self.agregar_al_carrito).pack(side='left', padx=5)
        
        # Frame de carrito
        frame_carrito = ttk.LabelFrame(frame_venta, text="Carrito de Compras", style='TLabelframe')
        frame_carrito.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Tabla del carrito
        columns = ("Producto", "Precio Unitario", "Cantidad", "Subtotal", "")
        self.tree = ttk.Treeview(frame_carrito, columns=columns, show='headings')
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        self.tree.column("Producto", width=200)
        self.tree.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Frame de total y pago
        frame_pago = ttk.Frame(frame_venta, style='TFrame')
        frame_pago.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(frame_pago, text="Total:", font=('Arial', 12, 'bold')).pack(side='left', padx=5)
        self.total_label = ttk.Label(frame_pago, text="$0.00", font=('Arial', 12, 'bold'))
        self.total_label.pack(side='left', padx=5)
        
        ttk.Label(frame_pago, text="Efectivo:", font=('Arial', 12)).pack(side='left', padx=5)
        ttk.Entry(frame_pago, textvariable=self.efectivo_var, width=10, font=('Arial', 12)).pack(side='left', padx=5)
        
        ttk.Label(frame_pago, text="Cambio:", font=('Arial', 12)).pack(side='left', padx=5)
        ttk.Label(frame_pago, textvariable=self.cambio_var, font=('Arial', 12)).pack(side='left', padx=5)
        
        # Botones de acción
        frame_botones = ttk.Frame(frame_venta, style='TFrame')
        frame_botones.pack(fill='x', padx=5, pady=5)
        
        # Frame para botones de la izquierda
        frame_botones_izq = ttk.Frame(frame_botones, style='TFrame')
        frame_botones_izq.pack(side='left')
        
        ttk.Button(frame_botones_izq, text="Calcular Cambio", command=self.calcular_cambio).pack(side='left', padx=5)
        ttk.Button(frame_botones_izq, text="Cobrar", command=self.cobrar_venta, style='Accent.TButton').pack(side='left', padx=5)
        
        # Frame para botones de la derecha
        frame_botones_der = ttk.Frame(frame_botones, style='TFrame')
        frame_botones_der.pack(side='right')
        
        ttk.Button(frame_botones_der, text="Cancelar Venta", command=self.cancelar_venta).pack(side='right', padx=5)
        ttk.Button(frame_botones_der, text="Eliminar Producto", command=self.eliminar_producto_seleccionado, style='Danger.TButton').pack(side='right', padx=5)
    
    def crear_pestana_inventario(self, notebook):
        frame_inventario = ttk.Frame(notebook, style='TFrame')
        notebook.add(frame_inventario, text="Inventario")
        
        # Frame para controles de inventario
        frame_controles = ttk.Frame(frame_inventario)
        frame_controles.pack(fill='x', padx=5, pady=5)
        
        # Botones de acciones
        ttk.Button(frame_controles, text="Agregar Producto", command=self.mostrar_formulario_producto).pack(side='left', padx=5)
        ttk.Button(frame_controles, text="Actualizar", command=self.actualizar_tabla_inventario).pack(side='left', padx=5)
        ttk.Button(frame_controles, text="Eliminar Producto", command=self.eliminar_producto_seleccionado, style='Danger.TButton').pack(side='left', padx=5)
        
        # Barra de búsqueda
        frame_busqueda = ttk.Frame(frame_controles)
        frame_busqueda.pack(side='right', fill='x', expand=True)
        
        self.busqueda_inventario_var = tk.StringVar()
        ttk.Entry(frame_busqueda, textvariable=self.busqueda_inventario_var).pack(side='left', fill='x', expand=True, padx=5)
        ttk.Button(frame_busqueda, text="Buscar", command=self.buscar_en_inventario).pack(side='left', padx=5)
        
        # Tabla de inventario
        frame_tabla = ttk.Frame(frame_inventario)
        frame_tabla.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Crear Treeview
        columns = ("Código", "Nombre", "Precio", "Existencias", "")
        self.tree_inventario = ttk.Treeview(frame_tabla, columns=columns, show='headings')
        
        # Configurar columnas
        for col in columns:
            self.tree_inventario.heading(col, text=col)
            self.tree_inventario.column(col, width=100)
        
        # Ajustar ancho de columnas
        self.tree_inventario.column("Nombre", width=200)
        self.tree_inventario.column("", width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient='vertical', command=self.tree_inventario.yview)
        self.tree_inventario.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.tree_inventario.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Evento de doble clic para editar
        self.tree_inventario.bind('<Double-1>', self.editar_producto_desde_tabla)
        
        # Cargar datos iniciales
        self.actualizar_tabla_inventario()
    
    def crear_pestana_corte(self, notebook):
        frame_corte = ttk.Frame(notebook, style='TFrame')
        notebook.add(frame_corte, text="Corte de Caja")
        
        # Frame para controles
        frame_controles = ttk.Frame(frame_corte)
        frame_controles.pack(fill='x', padx=5, pady=5)
        
        # Selector de fecha
        ttk.Label(frame_controles, text="Fecha:").pack(side='left', padx=5)
        self.fecha_corte_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        ttk.Entry(frame_controles, textvariable=self.fecha_corte_var, width=10).pack(side='left', padx=5)
        
        ttk.Button(frame_controles, text="Generar Corte", command=self.generar_corte).pack(side='left', padx=5)
        ttk.Button(frame_controles, text="Hoy", command=self.establecer_fecha_hoy).pack(side='left', padx=5)
        ttk.Button(frame_controles, text="Eliminar Venta", command=self.eliminar_venta_seleccionada, style='Danger.TButton').pack(side='left', padx=5)
        
        # Frame para resumen
        frame_resumen = ttk.LabelFrame(frame_corte, text="Resumen del Día")
        frame_resumen.pack(fill='x', padx=5, pady=5)
        
        # Etiquetas para mostrar el resumen
        self.etiqueta_total_ventas = ttk.Label(frame_resumen, text="Total de ventas: $0.00", font=('Arial', 12, 'bold'))
        self.etiqueta_total_ventas.pack(pady=5)
        
        self.etiqueta_num_ventas = ttk.Label(frame_resumen, text="Número de ventas: 0")
        self.etiqueta_num_ventas.pack(pady=2)
        
        self.etiqueta_productos_vendidos = ttk.Label(frame_resumen, text="Productos vendidos: 0")
        self.etiqueta_productos_vendidos.pack(pady=2)
        
        # Frame para la tabla de ventas
        frame_tabla = ttk.Frame(frame_corte)
        frame_tabla.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Crear Treeview para las ventas
        columns = ("Hora", "Productos", "Total", "Efectivo", "Cambio")
        self.tree_ventas = ttk.Treeview(frame_tabla, columns=columns, show='headings')
        
        # Configurar columnas
        for col in columns:
            self.tree_ventas.heading(col, text=col)
            self.tree_ventas.column(col, width=100)
        
        # Ajustar ancho de columnas
        self.tree_ventas.column("Hora", width=100)
        self.tree_ventas.column("Productos", width=300)
        self.tree_ventas.column("Total", width=100)
        self.tree_ventas.column("Efectivo", width=100)
        self.tree_ventas.column("Cambio", width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient='vertical', command=self.tree_ventas.yview)
        self.tree_ventas.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.tree_ventas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Evento de doble clic para ver detalles
        self.tree_ventas.bind('<Double-1>', self.mostrar_detalle_venta)
        
        # Generar corte del día actual
        self.generar_corte()
    
    def crear_pestana_alertas(self, notebook):
        frame_alertas = ttk.Frame(notebook, style='TFrame')
        notebook.add(frame_alertas, text="Alertas")
        
        # Frame para controles
        frame_controles = ttk.Frame(frame_alertas)
        frame_controles.pack(fill='x', padx=5, pady=5)
        
        # Configuración de alertas
        ttk.Label(frame_controles, text="Nivel de alerta:").pack(side='left', padx=5)
        self.nivel_alerta_var = tk.IntVar(value=5)  # Valor predeterminado: 5 unidades
        ttk.Spinbox(frame_controles, from_=1, to=100, textvariable=self.nivel_alerta_var, width=5).pack(side='left', padx=5)
        
        ttk.Button(frame_controles, text="Actualizar", command=self.actualizar_alertas).pack(side='left', padx=5)
        
        # Frame para la tabla de alertas
        frame_tabla = ttk.Frame(frame_alertas)
        frame_tabla.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Crear Treeview para las alertas
        columns = ("Producto", "Existencias", "Estado")
        self.tree_alertas = ttk.Treeview(frame_tabla, columns=columns, show='headings')
        
        # Configurar columnas
        for col in columns:
            self.tree_alertas.heading(col, text=col)
            self.tree_alertas.column(col, width=100)
        
        # Ajustar ancho de columnas
        self.tree_alertas.column("Producto", width=300)
        self.tree_alertas.column("Existencias", width=100, anchor='center')
        self.tree_alertas.column("Estado", width=100, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient='vertical', command=self.tree_alertas.yview)
        self.tree_alertas.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.tree_alertas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Etiqueta para mostrar el resumen
        self.etiqueta_resumen_alertas = ttk.Label(frame_alertas, text="", font=('Arial', 10, 'bold'))
        self.etiqueta_resumen_alertas.pack(pady=5)
        
        # Cargar alertas iniciales
        self.actualizar_alertas()
    
    # ===== MÉTODOS PARA MANEJO DE VENTAS =====
    
    def buscar_producto(self):
        busqueda = self.busqueda_var.get().lower()
        if not busqueda:
            messagebox.showwarning("Búsqueda vacía", "Por favor ingresa un código o nombre de producto")
            return
            
        resultados = [p for p in self.productos if busqueda in p['nombre'].lower() or busqueda == p['codigo']]
        
        if not resultados:
            messagebox.showinfo("No encontrado", "No se encontraron productos que coincidan con la búsqueda")
            return
            
        if len(resultados) == 1:
            self.mostrar_detalle_producto(resultados[0])
        else:
            self.mostrar_lista_resultados(resultados)
    
    def mostrar_detalle_producto(self, producto):
        self.producto_actual = producto
        self.busqueda_var.set(f"{producto['nombre']} - ${producto['precio']:.2f}")
    
    def mostrar_lista_resultados(self, resultados):
        top = tk.Toplevel(self.root)
        top.title("Resultados de búsqueda")
        
        listbox = tk.Listbox(top, font=('Arial', 12), width=50)
        listbox.pack(fill='both', expand=True, padx=5, pady=5)
        
        for p in resultados:
            listbox.insert('end', f"{p['codigo']} - {p['nombre']} (${p['precio']:.2f})")
        
        def on_select(event):
            selection = listbox.curselection()
            if selection:
                self.mostrar_detalle_producto(resultados[selection[0]])
                top.destroy()
        
        listbox.bind('<<ListboxSelect>>', on_select)
        ttk.Button(top, text="Cancelar", command=top.destroy).pack(pady=5)
    
    def agregar_al_carrito(self):
        if not hasattr(self, 'producto_actual'):
            messagebox.showwarning("Error", "Por favor busca y selecciona un producto primero")
            return
            
        try:
            cantidad = int(self.cantidad_var.get())
            if cantidad <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número mayor a cero")
            return
            
        if cantidad > self.producto_actual['existencias']:
            messagebox.showerror("Error", f"No hay suficientes existencias. Solo quedan {self.producto_actual['existencias']} unidades")
            return
            
        # Verificar si el producto ya está en el carrito
        for item in self.carrito:
            if item['codigo'] == self.producto_actual['codigo']:
                item['cantidad'] += cantidad
                self.actualizar_carrito()
                return
        
        # Si no está en el carrito, lo agregamos
        nuevo_item = {
            'codigo': self.producto_actual['codigo'],
            'nombre': self.producto_actual['nombre'],
            'precio': self.producto_actual['precio'],
            'cantidad': cantidad
        }
        self.carrito.append(nuevo_item)
        self.actualizar_carrito()
    
    def actualizar_carrito(self):
        # Limpiar el treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar los items del carrito
        self.total_venta = 0
        for item in self.carrito:
            subtotal = item['precio'] * item['cantidad']
            self.total_venta += subtotal
            self.tree.insert('', 'end', values=(
                item['nombre'],
                f"${item['precio']:.2f}",
                item['cantidad'],
                f"${subtotal:.2f}",
                "❌"  # Para eliminar
            ))
        
        self.total_label.config(text=f"${self.total_venta:.2f}")
        
        # Configurar evento para eliminar items
        self.tree.bind('<ButtonRelease-1>', self.eliminar_del_carrito)
    
    def eliminar_del_carrito(self, event):
        region = self.tree.identify_region(event.x, event.y)
        if region == 'cell':
            col = self.tree.identify_column(event.x)
            if col == '#5':  # Columna de eliminar
                item = self.tree.identify_row(event.y)
                if item:
                    index = self.tree.index(item)
                    del self.carrito[index]
                    self.actualizar_carrito()
    
    def calcular_cambio(self):
        try:
            efectivo = float(self.efectivo_var.get())
            if efectivo < self.total_venta:
                messagebox.showerror("Error", "El efectivo debe ser mayor o igual al total")
                return
                
            cambio = efectivo - self.total_venta
            self.cambio_var.set(f"${cambio:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Ingresa una cantidad válida")
    
    def cobrar_venta(self):
        if not self.carrito:
            messagebox.showwarning("Carrito vacío", "No hay productos en el carrito")
            return
            
        if not self.efectivo_var.get():
            messagebox.showwarning("Falta efectivo", "Ingresa la cantidad con la que pagará el cliente")
            return
            
        if not self.cambio_var.get():
            self.calcular_cambio()
            
        # Registrar la venta
        venta = {
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'productos': self.carrito.copy(),
            'total': self.total_venta,
            'efectivo': float(self.efectivo_var.get()),
            'cambio': float(self.cambio_var.get().replace('$', ''))
        }
        
        # Guardar la venta en el historial
        if not os.path.exists('ventas.json'):
            with open('ventas.json', 'w') as f:
                json.dump([], f)
                
        with open('ventas.json', 'r+') as f:
            ventas = json.load(f)
            ventas.append(venta)
            f.seek(0)
            json.dump(ventas, f, indent=4)
        
        # Actualizar existencias
        for item in self.carrito:
            for producto in self.productos:
                if producto['codigo'] == item['codigo']:
                    producto['existencias'] -= item['cantidad']
        
        self.guardar_productos()
        
        # Mostrar ticket
        self.mostrar_ticket(venta)
        
        # Reiniciar la venta
        self.cancelar_venta()
    
    def mostrar_ticket(self, venta):
        top = tk.Toplevel(self.root)
        top.title("Ticket de Venta")
        
        frame = ttk.Frame(top)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Encabezado
        ttk.Label(frame, text="TIENDITA MEXICANA", font=('Arial', 14, 'bold')).pack()
        ttk.Label(frame, text="Ticket de Venta", font=('Arial', 12)).pack()
        ttk.Label(frame, text=f"Fecha: {venta['fecha']}").pack(anchor='w')
        
        # Productos
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=5)
        for p in venta['productos']:
            subtotal = p['precio'] * p['cantidad']
            ttk.Label(frame, 
                     text=f"{p['cantidad']} x {p['nombre']} @ ${p['precio']:.2f} = ${subtotal:.2f}",
                     font=('Arial', 10)).pack(anchor='w')
        
        # Totales
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=5)
        ttk.Label(frame, text=f"Total: ${venta['total']:.2f}", font=('Arial', 10, 'bold')).pack(anchor='e')
        ttk.Label(frame, text=f"Efectivo: ${venta['efectivo']:.2f}").pack(anchor='e')
        ttk.Label(frame, text=f"Cambio: ${venta['cambio']:.2f}", font=('Arial', 10, 'bold')).pack(anchor='e')
        
        # Pie
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=5)
        ttk.Label(frame, text="¡Graxico por su compra!", font=('Arial', 10, 'italic')).pack(pady=5)
        
        ttk.Button(top, text="Cerrar", command=top.destroy).pack(pady=10)
    
    def cancelar_venta(self):
        self.carrito = []
        self.actualizar_carrito()
        self.busqueda_var.set("")
        self.cantidad_var.set("1")
        self.efectivo_var.set("")
        self.cambio_var.set("")
        if hasattr(self, 'producto_actual'):
            delattr(self, 'producto_actual')

    # ===== MÉTODOS PARA MANEJO DE INVENTARIO =====
    
    def actualizar_tabla_inventario(self):
        # Limpiar tabla
        for item in self.tree_inventario.get_children():
            self.tree_inventario.delete(item)
        
        # Cargar productos
        for p in self.productos:
            self.tree_inventario.insert('', 'end', values=(
                p['codigo'],
                p['nombre'],
                f"${p['precio']:.2f}",
                p['existencias'],
                "✏️"  # Ícono de editar
            ))
    
    def buscar_en_inventario(self):
        busqueda = self.busqueda_inventario_var.get().lower()
        if not busqueda:
            self.actualizar_tabla_inventario()
            return
            
        resultados = [p for p in self.productos 
                     if (busqueda in p['nombre'].lower() or 
                         busqueda in p['codigo'].lower())]
        
        # Limpiar tabla
        for item in self.tree_inventario.get_children():
            self.tree_inventario.delete(item)
            
        # Mostrar resultados
        for p in resultados:
            self.tree_inventario.insert('', 'end', values=(
                p['codigo'],
                p['nombre'],
                f"${p['precio']:.2f}",
                p['existencias'],
                "✏️"
            ))
    
    def mostrar_formulario_producto(self, producto=None):
        top = tk.Toplevel(self.root)
        top.title("Nuevo Producto" if not producto else "Editar Producto")
        
        # Variables del formulario
        codigo_var = tk.StringVar(value=producto['codigo'] if producto else '')
        nombre_var = tk.StringVar(value=producto['nombre'] if producto else '')
        precio_var = tk.StringVar(value=f"{producto['precio']:.2f}" if producto else '0.00')
        existencias_var = tk.StringVar(value=producto['existencias'] if producto else '0')
        
        # Función para validar números
        def validar_numero(P):
            if P == '':
                return True
            try:
                float(P)
                return True
            except ValueError:
                return False
        
        # Configurar validación
        vcmd = (top.register(validar_numero), '%P')
        
        # Campos del formulario
        ttk.Label(top, text="Código:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        ttk.Entry(top, textvariable=codigo_var).grid(row=0, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(top, text="Nombre:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        ttk.Entry(top, textvariable=nombre_var).grid(row=1, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(top, text="Precio:").grid(row=2, column=0, padx=5, pady=5, sticky='e')
        ttk.Entry(top, textvariable=precio_var, validate='key', validatecommand=vcmd).grid(row=2, column=1, padx=5, pady=5, sticky='we')
        
        ttk.Label(top, text="Existencias:").grid(row=3, column=0, padx=5, pady=5, sticky='e')
        ttk.Spinbox(top, from_=0, to=9999, textvariable=existencias_var, width=10).grid(row=3, column=1, padx=5, pady=5, sticky='w')
        
        # Botones
        frame_botones = ttk.Frame(top)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=10)
        
        def guardar_producto():
            try:
                nuevo_producto = {
                    'codigo': codigo_var.get().strip(),
                    'nombre': nombre_var.get().strip(),
                    'precio': float(precio_var.get() or '0'),
                    'existencias': int(existencias_var.get() or '0')
                }
                
                if not nuevo_producto['codigo'] or not nuevo_producto['nombre']:
                    messagebox.showerror("Error", "El código y el nombre son campos obligatorios")
                    return
                
                if nuevo_producto['precio'] < 0 or nuevo_producto['existencias'] < 0:
                    messagebox.showerror("Error", "El precio y las existencias deben ser números positivos")
                    return
                
                # Si es edición
                if producto:
                    for i, p in enumerate(self.productos):
                        if p['codigo'] == producto['codigo']:
                            self.productos[i] = nuevo_producto
                            break
                else:
                    # Verificar si ya existe un producto con el mismo código
                    for p in self.productos:
                        if p['codigo'] == nuevo_producto['codigo']:
                            messagebox.showerror("Error", f"Ya existe un producto con el código: {nuevo_producto['codigo']}")
                            return
                    self.productos.append(nuevo_producto)
                
                self.guardar_productos()
                self.actualizar_tabla_inventario()
                top.destroy()
                
            except ValueError as e:
                messagebox.showerror("Error", f"Error en los datos: {str(e)}")
        
        ttk.Button(frame_botones, text="Guardar", command=guardar_producto).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="Cancelar", command=top.destroy).pack(side='left', padx=5)
        
        # Centrar la ventana
        top.update_idletasks()
        width = top.winfo_width()
        height = top.winfo_height()
        x = (top.winfo_screenwidth() // 2) - (width // 2)
        y = (top.winfo_screenheight() // 2) - (height // 2)
        top.geometry(f'{width}x{height}+{x}+{y}')
    
    def editar_producto_desde_tabla(self, event):
        # Obtener el ítem seleccionado
        item = self.tree_inventario.identify('item', event.x, event.y)
        if not item:
            return
            
        # Obtener la columna en la que se hizo clic
        col = self.tree_inventario.identify_column(event.x)
        
        # Si se hizo clic en la columna de edición (ícono de lápiz)
        if col == '#5':
            # Obtener los valores del ítem
            valores = self.tree_inventario.item(item, 'values')
            if not valores:
                return
                
            # Buscar el producto en la lista
            codigo = valores[0]
            producto = next((p for p in self.productos if p['codigo'] == codigo), None)
            
            if producto:
                self.mostrar_formulario_producto(producto)
    
    def eliminar_producto(self, codigo):
        if messagebox.askyesno("Confirmar", "¿Estás seguro de que deseas eliminar este producto?"):
            self.productos = [p for p in self.productos if p['codigo'] != codigo]
            self.guardar_productos()
            self.actualizar_tabla_inventario()
            messagebox.showinfo("Éxito", "Producto eliminado correctamente")
    
    def eliminar_producto_seleccionado(self):
        # Obtener el ítem seleccionado en la tabla de inventario
        seleccion = self.tree_inventario.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor, selecciona un producto para eliminar")
            return
            
        # Obtener el código del producto seleccionado
        item = self.tree_inventario.item(seleccion[0])
        valores = item['values']
        if not valores:
            return
            
        codigo = valores[0]  # El código está en la primera columna
        self.eliminar_producto(codigo)
    
    def eliminar_venta_seleccionada(self):
        # Obtener el ítem seleccionado en la tabla de ventas
        seleccion = self.tree_ventas.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor, selecciona una venta para eliminar")
            return
            
        # Obtener la fecha y hora de la venta seleccionada
        item = self.tree_ventas.item(seleccion[0])
        valores = item['values']
        if not valores:
            return
            
        # Preguntar confirmación
        if not messagebox.askyesno("Confirmar", "¿Estás seguro de que deseas eliminar esta venta?\nEsta acción no se puede deshacer."):
            return
            
        # Cargar todas las ventas
        if not os.path.exists('ventas.json'):
            return
            
        with open('ventas.json', 'r') as f:
            try:
                ventas = json.load(f)
            except json.JSONDecodeError:
                ventas = []
        
        # Encontrar y eliminar la venta
        hora_venta = valores[0]  # La hora está en la primera columna
        fecha_seleccionada = self.fecha_corte_var.get()
        
        # Filtrar la venta seleccionada
        ventas_actualizadas = []
        venta_encontrada = False
        
        for venta in ventas:
            fecha_venta = venta['fecha'].split()[0]  # Obtener solo la fecha
            hora_venta_guardada = venta['fecha'].split()[1]  # Obtener solo la hora
            
            # Si no coincide la fecha o la hora, mantener la venta
            if fecha_venta != fecha_seleccionada or hora_venta_guardada != hora_venta:
                ventas_actualizadas.append(venta)
            else:
                venta_encontrada = True
        
        if not venta_encontrada:
            messagebox.showerror("Error", "No se encontró la venta seleccionada")
            return
        
        # Guardar las ventas actualizadas
        with open('ventas.json', 'w') as f:
            json.dump(ventas_actualizadas, f, indent=4)
        
        messagebox.showinfo("Éxito", "Venta eliminada correctamente")
        
        # Actualizar la tabla de ventas
        self.generar_corte()
    
    # ===== MÉTODOS PARA CORTE DE CAJA =====
    
    def establecer_fecha_hoy(self):
        self.fecha_corte_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.generar_corte()
    
    def generar_corte(self):
        fecha_seleccionada = self.fecha_corte_var.get()
        
        try:
            # Validar formato de fecha
            datetime.strptime(fecha_seleccionada, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Usa YYYY-MM-DD")
            return
        
        if not os.path.exists('ventas.json'):
            ventas = []
        else:
            with open('ventas.json', 'r') as f:
                try:
                    ventas = json.load(f)
                except json.JSONDecodeError:
                    ventas = []
        
        # Filtrar ventas por fecha
        ventas_dia = [v for v in ventas if v['fecha'].startswith(fecha_seleccionada)]
        
        # Calcular totales
        total_ventas = sum(v['total'] for v in ventas_dia)
        total_efectivo = sum(v['efectivo'] for v in ventas_dia)
        total_cambio = sum(v['cambio'] for v in ventas_dia)
        total_productos = sum(sum(p['cantidad'] for p in v['productos']) for v in ventas_dia)
        
        # Actualizar resumen
        self.etiqueta_total_ventas.config(text=f"Total de ventas: ${total_ventas:,.2f}")
        self.etiqueta_num_ventas.config(text=f"Número de ventas: {len(ventas_dia)}")
        self.etiqueta_productos_vendidos.config(text=f"Productos vendidos: {total_productos}")
        
        # Limpiar tabla
        for item in self.tree_ventas.get_children():
            self.tree_ventas.delete(item)
        
        # Agregar ventas a la tabla
        for venta in sorted(ventas_dia, key=lambda x: x['fecha']):
            hora = datetime.strptime(venta['fecha'], "%Y-%m-%d %H:%M:%S").strftime("%H:%M:%S")
            productos = ", ".join(f"{p['nombre']} ({p['cantidad']})" for p in venta['productos'])
            
            self.tree_ventas.insert('', 'end', values=(
                hora,
                productos[:50] + "..." if len(productos) > 50 else productos,
                f"${venta['total']:.2f}",
                f"${venta['efectivo']:.2f}",
                f"${venta['cambio']:.2f}"
            ), tags=('venta',))
        
        # Ajustar el ancho de las columnas al contenido
        font_obj = font.nametofont("TkDefaultFont")
        for col in self.tree_ventas['columns']:
            self.tree_ventas.column(col, width=font_obj.measure(col) + 20)
        
        # Ajustar el ancho de las columnas al contenido
        for item in self.tree_ventas.get_children():
            for i, value in enumerate(self.tree_ventas.item(item)['values']):
                col_width = font_obj.measure(str(value)) + 20
                if self.tree_ventas.column(self.tree_ventas['columns'][i], width=None) < col_width:
                    self.tree_ventas.column(self.tree_ventas['columns'][i], width=col_width)
    
    def mostrar_detalle_venta(self, event):
        # Obtener el ítem seleccionado
        item = self.tree_ventas.identify('item', event.x, event.y)
        if not item:
            return
            
        # Obtener la fecha seleccionada y la hora de la venta
        fecha_seleccionada = self.fecha_corte_var.get()
        hora_venta = self.tree_ventas.item(item, 'values')[0]
        
        # Cargar las ventas del día
        if not os.path.exists('ventas.json'):
            return
            
        with open('ventas.json', 'r') as f:
            try:
                ventas = json.load(f)
            except json.JSONDecodeError:
                return
        
        # Buscar la venta específica
        for venta in ventas:
            if (venta['fecha'].startswith(fecha_seleccionada) and 
                venta['fecha'].endswith(hora_venta)):
                self.mostrar_ticket(venta)
                break
    
    # ===== MÉTODOS PARA ALERTAS =====
    
    def actualizar_alertas(self):
        # Limpiar tabla
        for item in self.tree_alertas.get_children():
            self.tree_alertas.delete(item)
        
        nivel_alerta = self.nivel_alerta_var.get()
        productos_bajos = [p for p in self.productos if p['existencias'] <= nivel_alerta]
        
        # Ordenar por existencias (de menor a mayor)
        productos_bajos.sort(key=lambda x: x['existencias'])
        
        # Contadores para el resumen
        criticos = 0
        advertencias = 0
        
        # Agregar productos a la tabla
        for producto in productos_bajos:
            existencias = producto['existencias']
            
            # Determinar el nivel de alerta
            if existencias == 0:
                estado = "AGOTADO"
                tag = 'agotado'
                criticos += 1
            elif existencias <= nivel_alerta // 2:
                estado = "CRÍTICO"
                tag = 'critico'
                criticos += 1
            else:
                estado = "BAJO"
                tag = 'bajo'
                advertencias += 1
            
            self.tree_alertas.insert('', 'end', values=(
                f"{producto['codigo']} - {producto['nombre']}",
                existencias,
                estado
            ), tags=(tag,))
        
        # Configurar etiquetas de estilo
        self.tree_alertas.tag_configure('agotado', background='#ffdddd', foreground='red', font=('Arial', 9, 'bold'))
        self.tree_alertas.tag_configure('critico', background='#fff3cd', foreground='#856404', font=('Arial', 9, 'bold'))
        self.tree_alertas.tag_configure('bajo', background='#e2f0fd', foreground='#004085', font=('Arial', 9))
        
        # Actualizar resumen
        total_alertas = len(productos_bajos)
        if total_alertas == 0:
            self.etiqueta_resumen_alertas.config(
                text="✅ No hay productos con inventario bajo",
                foreground='green'
            )
        else:
            mensaje = f"⚠️ Alertas de inventario: {total_alertas} productos"
            if criticos > 0:
                mensaje += f" ({criticos} críticos)"
            if advertencias > 0:
                mensaje += f" ({advertencias} advertencias)"
                
            self.etiqueta_resumen_alertas.config(
                text=mensaje,
                foreground='red' if criticos > 0 else 'orange'
            )
        
        # Mostrar notificación si hay productos agotados o en nivel crítico
        if criticos > 0 and not hasattr(self, 'notificacion_mostrada'):
            self.notificacion_mostrada = True
            self.mostrar_notificacion_alertas(criticos, advertencias)
    
    def mostrar_notificacion_alertas(self, criticos, advertencias):
        # Crear ventana de notificación
        top = tk.Toplevel(self.root)
        top.title("¡Atención! - Alertas de Inventario")
        
        # Hacer que la ventana sea modal
        top.transient(self.root)
        top.grab_set()
        
        # Configurar mensaje
        mensaje = "¡Atención!\n\n"
        
        if criticos > 0:
            mensaje += f"Tienes {criticos} producto(s) en nivel CRÍTICO o AGOTADO.\n"
        if advertencias > 0:
            mensaje += f"Tienes {advertencias} producto(s) con inventario bajo.\n"
        
        mensaje += "\nPor favor, revisa la pestaña de Alertas para más detalles."
        
        # Añadir widgets
        ttk.Label(top, text=mensaje, justify='left', padding=10).pack(padx=10, pady=5)
        
        # Botón para ir a la pestaña de alertas
        def ir_a_alertas():
            notebook = self.root.nametowidget(notebook.select())
            notebook.select(3)  # Índice de la pestaña de alertas
            top.destroy()
        
        frame_botones = ttk.Frame(top)
        frame_botones.pack(pady=10)
        
        ttk.Button(frame_botones, text="Ir a Alertas", command=ir_a_alertas).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="Cerrar", command=top.destroy).pack(side='left', padx=5)
        
        # Centrar la ventana
        top.update_idletasks()
        width = 400
        height = 200
        x = (top.winfo_screenwidth() // 2) - (width // 2)
        y = (top.winfo_screenheight() // 2) - (height // 2)
        top.geometry(f'{width}x{height}+{x}+{y}')

if __name__ == "__main__":
    root = tk.Tk()
    app = TienditaApp(root)
    root.mainloop()
