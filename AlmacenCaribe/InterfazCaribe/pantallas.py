#importar librerias , paquetes y modulos
import tkinter as tk
from tkinter import ttk
import tkinter.messagebox as messagebox
from tkinter.ttk import Combobox 
#para el logo del almacen
from PIL import ImageTk, Image
#importar paquetes . modulo importar clase
from LogicaCaribe.refrigerador import Refrigeradoras
from LogicaCaribe.lavadora import Lavadoras
from LogicaCaribe.cocina import Cocinas
from LogicaCaribe.licuadora import Licuadoras
#importa la libreria de sqlite3
import sqlite3

#clase que almacena la interfaz grafica
#hereda de tkinter
class Pantalla(tk.Tk):
    
    def __init__(self):
        super().__init__() #constructor de la clase padre tkinter
        self.title("Sistema de gestión de de inventarios Almacén Caribe")
        self.iconbitmap("AlmacenCaribe/freezer.ico")
        self.refrigeradoras=[]
        self.lavadoras=[]
        self.cocinas=[]
        self.licuadoras=[]
        #atributos para usuario
        self.user=tk.StringVar()
        self.passw=tk.StringVar()
        #atributos control de ventanas y pasos
        self.codigobloqueo=tk.IntVar()
        self.pasosmenu=tk.IntVar()
        #atributos para producto
        self.codigo=tk.StringVar()
        self.categoria=tk.StringVar()
        self.marca=tk.StringVar()
        self.modelo=tk.StringVar()
        self.existencias=tk.StringVar()
        self.proveedor=tk.StringVar()
        self.precio=tk.StringVar()
        self.garantia=tk.StringVar()
        self.fechaing=tk.StringVar()
        self.extrau=tk.StringVar()
        self.extrad=tk.StringVar()
        self.miframe=None
        self.inicio()

     


    

#CRUD create, read, update, delete
#inicio de metodos para CRUD (Crear (agregar) , leer(mostrar), modificar(actualizar) y borrar(eliminar) )
    
    def agregar_producto(self):
        #se destruye el frame inicial
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("1100x600")
        self.primeraplicar=tk.Button(self.miframe, text="Aplicar", font=("Times New Roman", 17, "bold"), command=self.aplicar_seleccion_agregar).grid(row=1, column=2, padx=5, pady=5)
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\nAgregar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        
        ecategorias=tk.Label(self.miframe, text="Categoría:",font=("Times New Roman", 17, "bold"))
        ecategorias.grid(row=1, column = 0 , padx=5, pady=10)
        #Lista de opciones del combobox
        opciones=["Refrigeradoras", "Lavadoras" , "Cocinas", "Licuadoras"]
        #Crear combobox
        self.combo=Combobox(self.miframe, values=opciones, state="readonly",font=("Times New Roman", 17, "bold"))
        self.combo.current(0)
        self.combo.grid(row=1, column=1, padx=5, pady=2)
        #botones de regresar y salir
        tk.Button(self.miframe, text="Regresar al Menú",command=self.regresar_menu, font=("Times New Roman", 17, "bold")).grid(row=12, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=12, column=0, padx=5, pady=5)

    def actualizar_producto(self):
         #se destruye el frame inicial
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("1100x600")
        self.primeraplicar=tk.Button(self.miframe, text="Aplicar", font=("Times New Roman", 17, "bold"), command=self.aplicar_seleccion_actualizar).grid(row=1, column=2, padx=5, pady=5)
        etitulo= tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\nActualizar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        
        ecodigo=tk.Label(self.miframe, text="Código:",font=("Times New Roman", 17, "bold"))
        ecodigo.grid(row=1, column = 0 , padx=5, pady=5)
        
        entry2=tk.Entry(self.miframe,textvariable=self.codigo,font=("Times New Roman", 17, "bold")).grid(row=1, column=1, padx=5, pady=5)
       
       
        eprecio=tk.Label(self.miframe, text="Precio:",font=("Times New Roman", 17, "bold"))
        eprecio.grid(row=2, column = 0 , padx=5, pady=2)
        
        entry3=tk.Entry(self.miframe,textvariable=self.precio,font=("Times New Roman", 17, "bold")).grid(row=2, column=1, padx=5, pady=5)
       

        tk.Button(self.miframe, text="Regresar al Menú",command=self.regresar_menu, font=("Times New Roman", 17, "bold")).grid(row=12, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=12, column=0, padx=5, pady=5)

    def eliminar_producto(self):
        #eliminar frame inicial
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("1100x600") 
        #etiquetas
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nEliminar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        ecodigo=tk.Label(self.miframe, text="Código:",font=("Times New Roman", 17, "bold"))
        ecodigo.grid(row=2, column = 0 , padx=5, pady=5)
        #campo para ingresar codigo
        self.entry3=tk.Entry(self.miframe,textvariable=self.codigo,font=("Times New Roman", 17, "bold")).grid(row=2, column=1, padx=5, pady=5)
       
        boton=tk.Button(self.miframe, text="Consultar", command=self.aplicar_seleccion_buscar,font=("Times New Roman", 17, "bold"))
        boton.grid(row= 2, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Eliminar",command=self.aplicar_seleccion_eliminar, font=("Times New Roman", 17, "bold")).grid(row=6, column=1, padx=5, pady=5)

        tk.Button(self.miframe, text="Regresar al Menú",command=self.regresar_menu, font=("Times New Roman", 17, "bold")).grid(row=6, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=6, column=0, padx=5, pady=5)

    def buscar_producto(self):
         #se destruye el frame inicial
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("1100x600") 
        #etiquetas
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nBuscar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        ecodigo=tk.Label(self.miframe, text="Código:",font=("Times New Roman", 17, "bold"))
        ecodigo.grid(row=2, column = 0 , padx=5, pady=5)
        #campo para ingresar el codigo
        entry3=tk.Entry(self.miframe,textvariable=self.codigo,font=("Times New Roman", 17, "bold")).grid(row=2, column=1, padx=5, pady=5)
       
        boton=tk.Button(self.miframe, text="Consultar",command=self.aplicar_seleccion_buscar,font=("Times New Roman", 17, "bold"))
        boton.grid(row= 2, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Regresar al Menú",command=self.regresar_menu, font=("Times New Roman", 17, "bold")).grid(row=6, column=2 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=6, column=0, padx=5, pady=5)

    def mostrar_productos(self):
         #se destruye el frame inicial
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("1100x600") 
        #etiquetas
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nInventario de productos",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        ecategorias=tk.Label(self.miframe, text="Categorías",font=("Times New Roman", 17, "bold"))
        ecategorias.grid(row=2, column = 0 , padx=5, pady=10)
        #Lista de opciones del combobox
        opciones=["Refrigeradoras", "Lavadoras" , "Cocinas", "Licuadoras"]

        #Crear combobox
        self.combo=Combobox(self.miframe, values=opciones, state="readonly",font=("Times New Roman", 17, "bold"))
        self.combo.current(0)
        self.combo.grid(row=2, column=1, padx=5, pady=10)
       
        boton=tk.Button(self.miframe, text="Mostrar", command=self.aplicar_seleccion_mostrar,font=("Times New Roman", 17, "bold"))
        boton.grid(row= 2, column=2 , padx=5, pady=10)  

        tk.Button(self.miframe, text="Regresar al Menú",command=self.regresar_menu, font=("Times New Roman", 17, "bold")).grid(row=6, column=3 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=6, column=0, padx=5, pady=5)
      

   

    def aplicar_seleccion_buscar(self):
        ocultar4=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold"))
        ocultar4.grid(row= 2, column=2 , padx=5, pady=5)
        tk.Button(self.miframe, text="Regresar al Menú",command=self.borrar_cambios, font=("Times New Roman", 17, "bold")).grid(row=6, column=2 , padx=5, pady=5)
        self.tabla=ttk.Treeview(self, columns=("#1","#2","#3","#4","#5","#6","#7","#8","#9","#10"))
        self.tabla.pack(padx=20, pady=0)
         #scrollbar horizontal
        scrollx=ttk.Scrollbar(self.miframe, command=self.tabla.xview, orient=tk.HORIZONTAL)
        scrollx.grid(row=9, column=1, padx=5, pady=0, rowspan=7 ,sticky="nsew")
        self.tabla.configure(xscrollcommand=scrollx.set)

        #ejecuta la consulta a la tabla 
        with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
            self.c= self.conector.cursor()
            #consulta a tabla solo muestra la fila donde el codigo es el ingresado en el entry
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Codigo LIKE ?""",[self.codigo.get()+"%"])
            for row in rows:
                print("insertando datos")
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10], row[11]))
                seleccion=row[2]
                print("se muestra el encabezado de ", seleccion)
                if seleccion == "Refrigeradoras":
                    #encabezado
                    self.tabla.heading("#0", text="Código", anchor="center")
                    self.tabla.heading("#1", text="Categoria")
                    self.tabla.heading("#2", text="Marca")
                    self.tabla.heading("#3",text="Modelo")
                    self.tabla.heading("#4",text="Existencias")
                    self.tabla.heading("#5",text="Proveedor")
                    self.tabla.heading("#6",text="Precio")
                    self.tabla.heading("#7",text="Garantia")
                    self.tabla.heading("#8",text="Fecha de ingreso")
                    self.tabla.heading("#9",text="Número de puertas")
                    self.tabla.heading("#10",text="Nivel de temperatura")
            
                if seleccion == "Lavadoras":
                    #encabezado
                    self.tabla.heading("#0", text="Código")
                    self.tabla.heading("#1", text="Categoria")
                    self.tabla.heading("#2", text="Marca")
                    self.tabla.heading("#3",text="Modelo")
                    self.tabla.heading("#4",text="Existencias")
                    self.tabla.heading("#5",text="Proveedor")
                    self.tabla.heading("#6",text="Precio")
                    self.tabla.heading("#7",text="Garantia")
                    self.tabla.heading("#8",text="Fecha de ingreso")
                    self.tabla.heading("#9",text="Modo lavado")
                    self.tabla.heading("#10",text="Color")

                if seleccion == "Cocinas":
                    #encabezado
                    self.tabla.heading("#0", text="Código")
                    self.tabla.heading("#1", text="Categoria")
                    self.tabla.heading("#2", text="Marca")
                    self.tabla.heading("#3",text="Modelo")
                    self.tabla.heading("#4",text="Existencias")
                    self.tabla.heading("#5",text="Proveedor")
                    self.tabla.heading("#6",text="Precio")
                    self.tabla.heading("#7",text="Garantia")
                    self.tabla.heading("#8",text="Fecha de ingreso")
                    self.tabla.heading("#9",text="Número de quemadores")
                    self.tabla.heading("#10",text="Conexión")
                
                if seleccion == "Licuadoras":
                    #encabezado
                    self.tabla.heading("#0", text="Código")
                    self.tabla.heading("#1", text="Categoria")
                    self.tabla.heading("#2", text="Marca")
                    self.tabla.heading("#3",text="Modelo")
                    self.tabla.heading("#4",text="Existencias")
                    self.tabla.heading("#5",text="Proveedor")
                    self.tabla.heading("#6",text="Precio")
                    self.tabla.heading("#7",text="Garantia")
                    self.tabla.heading("#8",text="Fecha de ingreso")
                    self.tabla.heading("#9",text="Velocidad")
                    self.tabla.heading("#10",text="Color")
                #modifica su ancho 
                self.tabla.column("#1",width=90,minwidth=75)
                self.tabla.column("#2",width=90,minwidth=75)
                self.tabla.column("#3",width=90,minwidth=75)
                self.tabla.column("#4",width=90,minwidth=75)
                self.tabla.column("#5",width=90,minwidth=75)
                self.tabla.column("#6",width=90,minwidth=75)
                self.tabla.column("#7",width=90,minwidth=75)
                self.tabla.column("#8",width=110,minwidth=75)
                self.tabla.column("#9",width=120,minwidth=75)
                self.tabla.column("#10",width=120,minwidth=75)

            if (list(self.tabla.get_children())==[]):
                messagebox.showerror("Error","Este electrodoméstico no esta en el inventario.")
                self.borrar_cambios()
            
        self.conector.commit() #guarda en la base de datos
        self.conector.close()  #cierra la conexion
       
        

    def aplicar_seleccion_eliminar(self):
        codigo= self.codigo.get()
        if len(codigo)>3:
            print("aplicar consulta eliminar de tabla")
            respuesta=messagebox.askyesno("Pregunta","¿Desea eliminar este producto?")
            if respuesta:
                print("El usuario eligio si")
                #ejecuta la consulta a la tabla 
                with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
                    self.c= self.conector.cursor()
                    #Borra de la tabla donde el codigo es el mismo del entry
                    self.c.execute("""DELETE FROM Electrodomesticos WHERE Codigo LIKE ?""",[self.codigo.get()+"%"])
                    messagebox.showinfo("Eliminar registro","Se ha eliminado de la base de datos este producto")
            else:
                print("El usuario dijo que no")
        else:
            respuesta=messagebox.askyesno("Pregunta","¿Desea eliminar toda la base de datos?")
            if respuesta:
                print("El usuario eligio si")  #realizar la salida
                with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
                    self.c= self.conector.cursor()
                    #Borra de la tabla todos los productos el entry esta vacio
                    self.c.execute("""DELETE FROM Electrodomesticos WHERE Codigo LIKE ?""",[self.codigo.get()+"%"])
                    messagebox.showinfo("Eliminar todos los registros","Se ha eliminado todos los productos de la base de datos ")
            else:
                print("El usuario elegio no") #cancelar
       


        
    #Boton extra: ordenar por precio de menor a mayor 
    def ordenar_menor_mayor(self):
        seleccion=self.combo.get()   
        #ejecuta la consulta a la tabla 
        with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
                self.c= self.conector.cursor() #utiliza un cursor para recorrer la base de datos
              
        print("Mostrando tabla de ", seleccion)

        if seleccion == "Refrigeradoras":
            #extrae de la tabla 
            productos=self.tabla.get_children()
            #recorre la tabla
            for i in productos:
            # borra cada elemento
                self.tabla.delete(i)
            
            #consulta a tabla solo muestra categoria refrigeradoras y se ordena de menor a mayor con Order by descendente
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Refrigeradoras' ORDER BY precio DESC""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10],row[11]))
            
            self.conector.commit()
            self.conector.close()

        if seleccion == "Lavadoras":
            #extrae de la tabla 
            productos=self.tabla.get_children()
            #recorre la tabla
            for i in productos:
            # borra cada elemento
                self.tabla.delete(i)
            
            #consulta a tabla solo muestra categoria refrigeradoras y se ordena de menor a mayor con Order by descendente
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Lavadoras' ORDER BY precio DESC""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10],row[11]))
            
            self.conector.commit()
            self.conector.close()

        if seleccion == "Cocinas":
            #extrae de la tabla 
            productos=self.tabla.get_children()
            #recorre la tabla
            for i in productos:
            # borra cada elemento
                self.tabla.delete(i)
            
            #consulta a tabla solo muestra categoria refrigeradoras y se ordena de menor a mayor con Order by descendente
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Cocinas' ORDER BY precio DESC""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10],row[11]))
            
            self.conector.commit()
            self.conector.close()

        if seleccion == "Licuadoras":
            #extrae de la tabla 
            productos=self.tabla.get_children()
            #recorre la tabla
            for i in productos:
            # borra cada elemento
                self.tabla.delete(i)
            
            #consulta a tabla solo muestra categoria refrigeradoras y se ordena de menor a mayor con Order by descendente
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Licuadoras' ORDER BY precio DESC""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10],row[11]))
            
            self.conector.commit()
            self.conector.close()
    

    def aplicar_seleccion_mostrar(self): 
        
        seleccion=self.combo.get()   
        ocultar1=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold"))
        ocultar1.grid(row=2, column = 0 , padx=5, pady=10)
        tk.Button(self.miframe, text="Regresar al Menú",command=self.borrar_cambios, font=("Times New Roman", 17, "bold")).grid(row=6, column=3 , padx=5, pady=5)
        ocultar2=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold")).grid(row=1, column = 2 , padx=5, pady=10)
        ocultar3=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold")).grid(row=2, column = 2 , padx=5, pady=10)
        ecategoria=tk.Label(self.miframe, text="Categoría:",font=("Times New Roman", 17, "bold"))
        ecategoria.grid(row=1, column = 0 , padx=5, pady=2)
        #Muestra segun la lista de opciones del combobox
        tk.Label(self.miframe, text=seleccion,font=("Times New Roman", 17, "bold")).grid(row=1, column = 1 , padx=5, pady=10)

        self.tabla=ttk.Treeview(self, columns=("#1","#2","#3","#4","#5","#6","#7","#8","#9","#10"))
        self.tabla.pack(padx=20, pady=20)
        #scrollbar para vertical y horizontal 
        #vertical
        scrolly=ttk.Scrollbar(self.miframe, command=self.tabla.yview, orient=tk.VERTICAL)
        scrolly.grid(row=12, column=6, padx=0, pady=0, rowspan=3, sticky="nsew")
        self.tabla.configure(yscrollcommand=scrolly.set)
        #horizontal
        scrollx=ttk.Scrollbar(self.miframe, command=self.tabla.xview, orient=tk.HORIZONTAL)
        scrollx.grid(row=9, column=1, padx=5, pady=0, rowspan=7 ,sticky="nsew")
        self.tabla.configure(xscrollcommand=scrollx.set)

        #boton ordenar por precio
        botonorden= tk.Button(self.miframe, text="Ordenar por precio", command=self.ordenar_menor_mayor,font=("Times New Roman", 17, "bold"))
        botonorden.grid(row=2, column=3 , padx=5, pady=5)
        #extrae de la tabla 
        productos=self.tabla.get_children()
        #recorre la tabla
        for i in productos:
           # borra cada elemento
           self.tabla.delete(i)
        
        #conecta la base de datos 
        with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
                self.c= self.conector.cursor()

        if seleccion == "Refrigeradoras":

            #consulta a tabla solo muestra categoria refrigeradoras
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Refrigeradoras'""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10], row[11]))
            
            self.conector.commit() #guarda en la base de datos
            self.conector.close() #cierra la conexion


            #encabezado
            self.tabla.heading("#0", text="Código", anchor="center")
            self.tabla.heading("#1", text="Categoria")
            self.tabla.heading("#2", text="Marca")
            self.tabla.heading("#3",text="Modelo")
            self.tabla.heading("#4",text="Existencias")
            self.tabla.heading("#5",text="Proveedor")
            self.tabla.heading("#6",text="Precio")
            self.tabla.heading("#7",text="Garantia")
            self.tabla.heading("#8",text="Fecha de ingreso")
            self.tabla.heading("#9",text="Número de puertas")
            self.tabla.heading("#10",text="Nivel de temperatura")
            
            
        if seleccion == "Lavadoras":
            #consulta a tabla solo categoria lavadoras
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Lavadoras'""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10], row[11]))
            
            self.conector.commit() #guarda en la base de datos
            self.conector.close() #cierra la conexion
           #encabezado
        
            self.tabla.heading("#0", text="Código")
            self.tabla.heading("#1", text="Categoria")
            self.tabla.heading("#2", text="Marca")
            self.tabla.heading("#3",text="Modelo")
            self.tabla.heading("#4",text="Existencias")
            self.tabla.heading("#5",text="Proveedor")
            self.tabla.heading("#6",text="Precio")
            self.tabla.heading("#7",text="Garantia")
            self.tabla.heading("#8",text="Fecha de ingreso")
            self.tabla.heading("#9",text="Modo lavado")
            self.tabla.heading("#10",text="Color")

        if seleccion == "Cocinas":
            #consulta a tabla solo categoria cocinas
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Cocinas'""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10], row[11]))
            
            self.conector.commit()
            self.conector.close()
           #encabezado
          
            self.tabla.heading("#0", text="Código")
            self.tabla.heading("#1", text="Categoria")
            self.tabla.heading("#2", text="Marca")
            self.tabla.heading("#3",text="Modelo")
            self.tabla.heading("#4",text="Existencias")
            self.tabla.heading("#5",text="Proveedor")
            self.tabla.heading("#6",text="Precio")
            self.tabla.heading("#7",text="Garantia")
            self.tabla.heading("#8",text="Fecha de ingreso")
            self.tabla.heading("#9",text="Número de quemadores")
            self.tabla.heading("#10",text="Conexión")
        
        if seleccion == "Licuadoras":
            #consulta a tabla solo categoria licuadoras
            rows=self.c.execute("""SELECT * FROM Electrodomesticos WHERE Categoria='Licuadoras'""")
           
            #insertar en tabla
            for row in rows:
                self.tabla.insert("", 0, text=row[1],values=(row[2],row[3],row[4], row[5],row[6],row[7],row[8],row[9],row[10], row[11]))
            
            self.conector.commit()
            self.conector.close()
            #encabezado
            self.tabla.heading("#0", text="Código")
            self.tabla.heading("#1", text="Categoria")
            self.tabla.heading("#2", text="Marca")
            self.tabla.heading("#3",text="Modelo")
            self.tabla.heading("#4",text="Existencias")
            self.tabla.heading("#5",text="Proveedor")
            self.tabla.heading("#6",text="Precio")
            self.tabla.heading("#7",text="Garantia")
            self.tabla.heading("#8",text="Fecha de ingreso")
            self.tabla.heading("#9",text="Velocidad")
            self.tabla.heading("#10",text="Color")
        
            #modifica su ancho 
        self.tabla.column("#1",width=90,minwidth=75)
        self.tabla.column("#2",width=90,minwidth=75)
        self.tabla.column("#3",width=90,minwidth=75)
        self.tabla.column("#4",width=90,minwidth=75)
        self.tabla.column("#5",width=90,minwidth=75)
        self.tabla.column("#6",width=90,minwidth=75)
        self.tabla.column("#7",width=90,minwidth=75)
        self.tabla.column("#8",width=110,minwidth=75)
        self.tabla.column("#9",width=120,minwidth=75)
        self.tabla.column("#10",width=120,minwidth=75) 

    def aplicar_seleccion_agregar(self):
        #obtiene la seleccion de categoria
        seleccion=self.combo.get()
        print("seleccion es ", seleccion)
        #etiquetas
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\nAgregar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        ocultar=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold")).grid(row=1, column = 2 , padx=5, pady=10)
      
        ecategoria=tk.Label(self.miframe, text="Categoría:",font=("Times New Roman", 17, "bold"))
        ecategoria.grid(row=1, column = 0 , padx=5, pady=2)
        #Muestra segun la lista de opciones del combobox
        tk.Label(self.miframe, text=("********",seleccion,"********"),font=("Times New Roman", 17, "bold")).grid(row=1, column = 1 , padx=5, pady=10)

        ecodigo=tk.Label(self.miframe, text="Código:",font=("Times New Roman", 17, "bold"))
        ecodigo.grid(row=2, column = 0 , padx=5, pady=2)
        
        entry4=tk.Entry(self.miframe,textvariable=self.codigo,font=("Times New Roman", 17, "bold")).grid(row=2, column=1, padx=5, pady=2)
       
        emarca=tk.Label(self.miframe, text="Marca:",font=("Times New Roman", 17, "bold"))
        emarca.grid(row=3, column = 0 , padx=5, pady=2)
        
       #Lista de opciones del combobox
        opciones=["WHIRLPOOL", "BLACK+DECKER"]
        #Crear combobox
        self.marca=Combobox(self.miframe, values=opciones, state="readonly",font=("Times New Roman", 17, "bold"))
        self.marca.current(0)
        self.marca.grid(row=3, column=1, padx=5, pady=2)

       
        emodelo=tk.Label(self.miframe, text="Modelo:",font=("Times New Roman", 17, "bold"))
        emodelo.grid(row=4, column = 0 , padx=5, pady=2)
        
        entry6=tk.Entry(self.miframe,textvariable=self.modelo,font=("Times New Roman", 17, "bold")).grid(row=4, column=1, padx=5, pady=2)
       
        eextistencia=tk.Label(self.miframe, text="Existencias:",font=("Times New Roman", 17, "bold"))
        eextistencia.grid(row=5, column = 0 , padx=5, pady=2)
        
        entry7=tk.Entry(self.miframe,textvariable=self.existencias,font=("Times New Roman", 17, "bold")).grid(row=5, column=1, padx=5, pady=2)
       
        eproveedor=tk.Label(self.miframe, text="Proveedor:",font=("Times New Roman", 17, "bold"))
        eproveedor.grid(row=6, column = 0 , padx=5, pady=2)

        #Lista de opciones del combobox
        opciones=["WHIRLPOOL", "BLACK+DECKER"]
        #Crear combobox
        self.proveedor=Combobox(self.miframe, values=opciones, state="readonly",font=("Times New Roman", 17, "bold"))
        self.proveedor.current(0)
        self.proveedor.grid(row=6, column=1, padx=5, pady=2)

        eprecio=tk.Label(self.miframe, text="Precio:",font=("Times New Roman", 17, "bold"))
        eprecio.grid(row=7, column = 0 , padx=5, pady=2)
        
        entry9=tk.Entry(self.miframe,textvariable=self.precio,font=("Times New Roman", 17, "bold")).grid(row=7, column=1, padx=5, pady=2)
       
        egarantia=tk.Label(self.miframe, text="Garantía:",font=("Times New Roman", 17, "bold"))
        egarantia.grid(row=8, column = 0 , padx=5, pady=2)
        
        entry10=tk.Entry(self.miframe,textvariable=self.garantia,font=("Times New Roman", 17, "bold")).grid(row=8, column=1, padx=5, pady=2)
       
        efechaing=tk.Label(self.miframe, text="Fecha de ingreso:",font=("Times New Roman", 17, "bold"))
        efechaing.grid(row=9, column = 0 , padx=5, pady=2)
        
        entry11=tk.Entry(self.miframe,textvariable=self.fechaing,font=("Times New Roman", 17, "bold")).grid(row=9, column=1, padx=5, pady=2)
        
        entry12=tk.Entry(self.miframe,textvariable=self.extrau,font=("Times New Roman", 17, "bold")).grid(row=10, column=1, padx=5, pady=2)
        entry13=tk.Entry(self.miframe,textvariable=self.extrad,font=("Times New Roman", 17, "bold")).grid(row=11, column=1, padx=5, pady=2)
        #segun la categoria
        if seleccion == "Refrigeradoras":
            print("se presentan los campos de ", seleccion)
            #refrigeradoras
            ecampoextra1=tk.Label(self.miframe, text="Número de puertas:",font=("Times New Roman", 17, "bold")).grid(row=10, column = 0 , padx=5, pady=2)
            ecampoextra2=tk.Label(self.miframe, text="Niveles de temperatura:",font=("Times New Roman", 17, "bold")).grid(row=11, column = 0 , padx=5, pady=2)

        if seleccion == "Lavadoras":
            print("se presentan los campos de ", seleccion)
            #lavadoras
            ecampoextra1=tk.Label(self.miframe, text="Modo de lavado:",font=("Times New Roman", 17, "bold")).grid(row=10, column = 0 , padx=5, pady=2)
            ecampoextra2=tk.Label(self.miframe, text="Color:",font=("Times New Roman", 17, "bold")).grid(row=11, column = 0 , padx=5, pady=2)
            
        if seleccion == "Cocinas":
            print("se presentan los campos de ", seleccion)
            #cocinas
            ecampoextra1=tk.Label(self.miframe, text="Número de quemadores:",font=("Times New Roman", 17, "bold")).grid(row=10, column = 0 , padx=5, pady=2)
            ecampoextra2=tk.Label(self.miframe, text="Conexión:",font=("Times New Roman", 17, "bold")).grid(row=11, column = 0 , padx=5, pady=2)
            #Lista de opciones del combobox   
            opciones=["ELECTRICA", "GAS" ]
            #Crear combobox
            self.comboconex=Combobox(self.miframe, values=opciones, state="readonly",font=("Times New Roman", 17, "bold"))
            self.comboconex.current(0)
            self.comboconex.grid(row=11, column=1, padx=5, pady=2)

        if seleccion=="Licuadoras":
            print("se presentan los campos de ", seleccion) 
            #licuadoras
            ecampoextra1=tk.Label(self.miframe, text="Velocidad:",font=("Times New Roman", 17, "bold")).grid(row=10, column = 0 , padx=5, pady=2)
            ecampoextra2=tk.Label(self.miframe, text="Color:",font=("Times New Roman", 17, "bold")).grid(row=11, column = 0 , padx=5, pady=2)
        #boton para validar los datos
        tk.Button(self.miframe, text="Guardar", command=self.validacion, font=("Times New Roman", 17, "bold")).grid(row=12, column=1, padx=5, pady=5)
        
           
            
    #metodo para validar los datos ingresados en los campos
    def validacion(self):
        seleccion=self.combo.get()
        self.categoria=seleccion
        exito=0
        paso=0
        #aqui van los generales
        codigo=self.codigo.get()
        existencias=self.existencias.get()
        garantia=self.garantia.get()
        campo1=self.extrau.get()
        campo2=self.extrad.get()
        if len(codigo)>1:
            for i in codigo:  
                if i in '0123456789':
                    exito=1
        else:
            exito=0 
            messagebox.showerror("Error", "El código no debe contener letras")
        if exito==1:
            paso=+1
            messagebox.showinfo("Informacion", "El código es valido")

        if len(existencias)>0:
            for i in existencias:  
                if i in '123456789':
                    exito=1
                else:
                    exito=0 
                    messagebox.showerror("Error", "El número de existencias no es válido")
        if exito==1:
            paso=+1
            messagebox.showinfo("Informacion", "El número de existencias es válido")
        
        if len(garantia)>0:
            for i in garantia:  
                if i in '123456789':
                    exito=1
                else:
                    exito=0 
                    messagebox.showerror("Error", "El número de años de garantia no es válido")
            
        if exito==1:
            paso=+1
            messagebox.showinfo("Informacion", "La garantia es válida")
    
        #especifico
        if seleccion == "Refrigeradoras":
        # validar el numero de puertas
            if len(campo1)>0:
                for i in campo1:  
                    if i in '0':
                        exito=0
                        messagebox.showerror("Error", "El número de puertas no es válido")
                    else:
                        exito=1       
            if exito==1:
                paso=+1
                messagebox.showinfo("Informacion", "El número de puertas es válido")
            #validar el nivel de temperatura
            if len(campo2)>0:
                for i in campo2:  
                    if i in '1235467':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El nivel de temperatura no es válido")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El nivel de temperatura es válido")
            
        if seleccion == "Lavadoras":
            # validar el modo de lavado
            if len(campo1)>0:
                for i in campo1:  
                    if i in '234567':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El número de modos de lavado no es válido")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El número de modos de lavado es válido")
        #validar el color
            if len(campo2)>0:

                for i in campo2:
                    if i not in '0123456789':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El color debe contener letras")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El color es valido")
            
        if seleccion == "Cocinas":
             # validar el numero de quemadores
            if len(campo1)>0:
                for i in campo1:  
                    if i in '46':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El número de quemadores no es válido")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El número de quemadores es válido")

        if seleccion=="Licuadoras":
            # validar la velocidad
            if len(campo1)>0:
                for i in campo1:  
                    if i in '2345678':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El número de velocidades no es válido")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El número velocidades es válido")
        #validar el color
            if len(campo2)>0:
                for i in campo2:
                    if i not in '0123456789':
                        exito=1
                    else:
                        exito=0 
                        messagebox.showerror("Error", "El color no debe contener letras")
                if exito==1:
                    paso=+1
                    messagebox.showinfo("Informacion", "El color es valido")
            
        if paso==5: 
            #instanciar objetos  POO 
            if seleccion == "Refrigeradoras":
                refrigeradora=Refrigeradoras(self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.extrad.get())
                self.refrigeradoras.append(refrigeradora)

            if seleccion == "Lavadoras":
                lavadora=Lavadoras(self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.extrad.get())
                self.lavadoras.append(lavadora)
            if seleccion == "Cocinas":
                cocina=Cocinas(self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.comboconex.get())
                self.cocinas.append(cocina)

            if seleccion == "licuadoras":
                licuadora=Licuadoras(self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.extrad.get())
                self.licuadoras.append(licuadora)

            
        #ingresar los datos a la tabla
            #conecta la base de datos
            tk.Button(self.miframe, text="Guardar en base de datos", command=self.guardar_bd, font=("Times New Roman", 17, "bold")).grid(row=12, column=1, padx=5, pady=5)
        else:
            messagebox.showerror("Error","Aun faltan campos por validar")
            self.codigo.set("")
            self.modelo.set("")
            self.existencias.set("")
            self.precio.set("")
            self.garantia.set("")
            self.fechaing.set("")
            self.extrau.set("")
            self.extrad.set("")

    def guardar_bd(self):
        #toma la categoria de la seleccion
        seleccion=self.combo.get()
        print("la self.categoria es",self.categoria)

        with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
            self.c= self.conector.cursor()
            #guarda los datos en la base de datos
            if seleccion == "Cocinas":
                #ejecuta la consulta para cocina tomando en cuenta el combobox
                self.c.execute("INSERT INTO Electrodomesticos VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?)",[self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.comboconex.get()])
            else:
                #ejecuta la consulta para los electrodomesticos tomando en cuenta todos los campos
                self.c.execute("INSERT INTO Electrodomesticos VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?)",[self.codigo.get(), self.combo.get(), self.marca.get(), self.modelo.get(), self.existencias.get(), self.proveedor.get() , self.precio.get(), self.garantia.get(),self.fechaing.get(),self.extrau.get(),self.extrad.get()])
        self.conector.commit()#guarda en la base de datos
        self.conector.close()#cierra la conexion
        #limpia los campos
        self.codigo.set("")
        self.modelo.set("")
        self.existencias.set("")
        self.precio.set("")
        self.garantia.set("")
        self.fechaing.set("")
        self.extrau.set("")
        self.extrad.set("")
        messagebox.showinfo("Información", "Los datos se guardaron en la base de datos")
        self.regresar_menu()



    def aplicar_seleccion_actualizar(self):
        #etiquetas
        ecodigo=tk.Label(self.miframe, text="Código:",font=("Times New Roman", 17, "bold")).grid(row=1, column = 0 , padx=5, pady=10)
        self.entry3=tk.Entry(self.miframe,textvariable=self.codigo,font=("Times New Roman", 17, "bold"), state="normal").grid(row=1, column=1, padx=5, pady=5)
       
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\nActualizar producto",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        ocultar=tk.Label(self.miframe, text="                ",font=("Times New Roman", 28, "bold")).grid(row=1, column = 2 , padx=5, pady=10)
         #ejecuta la consulta a la tabla 
        with sqlite3.connect("AlmacenCaribe/BD_Almacen_Caribe.db") as self.conector:
            self.c= self.conector.cursor()
            #consulta a tabla solo muestra la fila donde el codigo es el ingresado en el entry
            self.c.execute("""UPDATE Electrodomesticos SET Precio=? WHERE Codigo LIKE ?""",[self.precio.get(), self.codigo.get()+"%"])
                
            messagebox.showinfo("Información", f"El precio en el codigo {self.codigo.get()} se ha actualizado a ${self.precio.get()}")
            self.codigo.set("")
            self.precio.set("")
        self.conector.commit()
        self.conector.close()
            
    

    #Inicio de ventanas de menu, inicio de sesion botones de inicio y funcion salir
    
    def menu_gerente(self):
        #destruye el frame anterior
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("600x500") 
        self.codigo.set("")
        self.pasosmenu=1 # todos los comportamientos
        etitulo= tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nMenú de opciones",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        #agregar todos los botones para el gerente
        tk.Button(self.miframe, text="Agregar productos",command=self.agregar_producto,font=("Times New Roman", 17, "bold")).grid(row=1, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Actualizar producto",command=self.actualizar_producto,font=("Times New Roman", 17, "bold")).grid(row=2, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Eliminar productos",command=self.eliminar_producto,font=("Times New Roman", 17, "bold")).grid(row=3, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Mostrar productos",command=self.mostrar_productos,font=("Times New Roman", 17, "bold")).grid(row=4, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Buscar producto",command=self.buscar_producto,font=("Times New Roman", 17, "bold")).grid(row=5, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=6, column=1 , padx=5, pady=5)

    def borrar_cambios(self):
        #se encarga de limpiar el campo de codigo y eliminar la tabla actual y despues manda al usuario a su menu correspondiente
        self.codigo.set("")
        self.tabla.destroy()
        if self.pasosmenu==1:
            self.menu_gerente()
        else:
            self.menu_empleado()

    def regresar_menu(self):
        #se encarga de limpiar el campo de codigo y mandar directamente al menu segun el rol
        self.codigo.set("")
        if self.pasosmenu==1:
            self.menu_gerente()
        else:
            self.menu_empleado()

        

    
    def menu_empleado(self):
        #elimina el frame anterior
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("600x400") 
        self.pasosmenu=0 #comportamientos limitados
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nMenú de opciones",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)
        self.codigo.set(" ")
        tk.Button(self.miframe, text="Mostrar productos",command=self.mostrar_productos, font=("Times New Roman", 17, "bold")).grid(row=1, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Buscar producto",command=self.buscar_producto,font=("Times New Roman", 17, "bold")).grid(row=2, column=1 , padx=5, pady=5)

        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=3, column=1 , padx=5, pady=5)

    
        

    def inicio(self):
        #limpia la pantalla para mostrar los campos de inicio
        if self.miframe:
            self.miframe.destroy()
        self.miframe=tk.Frame(self)
        self.miframe.pack()
        self.geometry("600x470") 
        self.botones_inicio()
        
        etitulo=  tk.Label(self.miframe, text="Sistema de Gestión de Inventarios\nAlmacén Caribe\n\nInicio de sesión",font=("Times New Roman", 19, "bold"))
        etitulo.grid(row=0, column = 1, padx=5,pady=5)

        #logo del almacen esta renderizada 
        logo=Image.open("AlmacenCaribe/CARIBE.png")
        logoajustado=logo.resize((50,50))
        renderizada=ImageTk.PhotoImage(logoajustado)
        eimagen=tk.Label(self.miframe,image=renderizada)
        eimagen.image=renderizada  
        eimagen.grid(row=1, column=1, padx=5, pady=5)

        #etiquetas y campos para el ingreso de los datos del usuario
        eusuario=tk.Label(self.miframe, text="Usuario:",font=("Times New Roman", 17, "bold"))
        eusuario.grid(row=2, column = 1 , padx=5, pady=5)
        entry1=tk.Entry(self.miframe, textvariable=self.user, font=("Times New Roman", 17, "bold")).grid(row=3, column=1, padx=5, pady=5)
        econtrasena=tk.Label(self.miframe, text="Contraseña:",font=("Times New Roman", 17, "bold"))
        econtrasena.grid(row=4, column = 1 , padx=5, pady=5)
        entry2=tk.Entry(self.miframe,textvariable=self.passw, font=("Times New Roman", 17, "bold")).grid(row=5, column=1, padx=5, pady=5)
        self.codigobloqueo=0

    def botones_inicio(self):
        #estos dos botones son esenciales para llevar a cabo el sistema de autenticacion por login
        tk.Button(self.miframe, text="Ingresar",command=self.cargar_login, font=("Times New Roman", 17, "bold")).grid(row=6, column=1 , padx=5, pady=5)
        tk.Button(self.miframe, text="Salir",command=self.salir,font=("Times New Roman", 17, "bold")).grid(row=7, column=1 , padx=5, pady=5)

    def cargar_login(self):
        #se encarga de validar la identidad del usuario
        usuario=(self.user.get())
        contrasena=(self.passw.get())
        print("cargando login")
        if self.codigobloqueo<3: # tres intentos y se bloqueara
            if usuario=="gerente":
                if contrasena=="gcaribe": 
                    print("Pasa el ",usuario)
                    self.menu_gerente()
                else:
                    messagebox.showerror("Acceso denegado", "Contraseña incorrecta")       
            elif usuario=="empleado":
                if contrasena=="ecaribe":
                    print("Pasa el ",usuario)
                    self.menu_empleado()
                else:
                    messagebox.showerror("Acceso denegado", "Contraseña incorrecta")
            else:
                messagebox.showerror("Acceso denegado", "Credenciales incorrectas")
                self.codigobloqueo=self.codigobloqueo+1
                print("actualmente el bloqueo es ",self.codigobloqueo) 
                
        else:
            #bloqueo de seguridad
            messagebox.showwarning("BLOQUEO","BLOQUEO ACTIVADO\nSe enviara un correo electronico al gerente")
            print("Bloqueo activado")
            self.destroy()
        
    def salir(self):
        #preguntar antes de salir del programa 
        respuesta=messagebox.askyesno("Pregunta","¿Desea salir del programa?")
        if respuesta:
            print("El usuario eligio si")  #realizar la salida
            self.destroy() #destruir la ventana actual
        else:
            print("El usuario elegio no") #cancelar
       


        




