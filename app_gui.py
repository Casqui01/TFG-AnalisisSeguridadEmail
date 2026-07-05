import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
import os
import json
import threading
from Modulos.AnalisisCompleto import realizar_analisis_completo
from Modulos.AnalisisSPF import analizar_spf
from Modulos.AnalisisDMARC import analizar_dmarc
from Modulos.AnalisisDKIM import analizar_dkim_eml, analizar_dkim_exhaustivo, seleccionar_selectores_personalizados
from Modulos.AnalisisMX import analizar_mx
from Modulos.AnalisisSTARTTLS import analizar_starttls
from Modulos.GeneradorPDF import generar_pdf
from Modulos.GeneradorCSV import generar_csv
from Modulos.InterpretacionRegistros import interpretar_spf, interpretar_dmarc, interpretar_dkim
from Modulos.GestionSelectoresDKIM import cargar_selectores, guardar_selectores

# Configurar tema de CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class AppGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Analizador de Seguridad Email")
        self.geometry("1000x700")
        self.resizable(True, True)
        
        # Variables globales
        self.dominio_actual = None
        self.resultados_analisis = {}
        self.current_frame = None
        
        # Configurar grid
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Mostrar pantalla principal
        self.show_main_menu()
    
    def clear_window(self):
        """Limpiar la ventana actual"""
        if self.current_frame:
            self.current_frame.destroy()
    
    def show_main_menu(self):
        """Mostrar menú principal"""
        self.clear_window()
        
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        self.current_frame = main_frame
        
        # Título
        title_label = ctk.CTkLabel(
            main_frame,
            text="ANALIZADOR DE SEGURIDAD EMAIL",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#00A8FF"
        )
        title_label.grid(row=0, column=0, pady=30)
        
        # Descripción
        desc_label = ctk.CTkLabel(
            main_frame,
            text="Selecciona una opción para comenzar",
            font=ctk.CTkFont(size=14),
            text_color="#CCCCCC"
        )
        desc_label.grid(row=1, column=0, pady=10)
        
        # Botones
        btn_analisis = ctk.CTkButton(
            main_frame,
            text="Análisis Completo",
            font=ctk.CTkFont(size=16, weight="bold"),
            width=300,
            height=60,
            command=self.show_analisis_screen,
            fg_color="#00A8FF",
            hover_color="#0080CC"
        )
        btn_analisis.grid(row=2, column=0, pady=20)
        
        btn_selectores = ctk.CTkButton(
            main_frame,
            text="Gestión de Selectores DKIM",
            font=ctk.CTkFont(size=16, weight="bold"),
            width=300,
            height=60,
            command=self.show_selectores_screen,
            fg_color="#00A8FF",
            hover_color="#0080CC"
        )
        btn_selectores.grid(row=3, column=0, pady=20)
        
        btn_salir = ctk.CTkButton(
            main_frame,
            text="Salir",
            font=ctk.CTkFont(size=16, weight="bold"),
            width=300,
            height=60,
            command=self.quit,
            fg_color="#FF3333",
            hover_color="#CC0000"
        )
        btn_salir.grid(row=4, column=0, pady=20)
    
    def show_analisis_screen(self):
        """Mostrar pantalla de análisis"""
        self.clear_window()
        
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        self.current_frame = main_frame
        
        # Título
        title_label = ctk.CTkLabel(
            main_frame,
            text="ANÁLISIS COMPLETO DE SEGURIDAD EMAIL",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#00A8FF"
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=20)
        
        # Frame de entrada
        input_frame = ctk.CTkFrame(main_frame)
        input_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=10)
        
        label_dominio = ctk.CTkLabel(
            input_frame,
            text="Dominio:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_dominio.pack(side="left", padx=10)
        
        self.entry_dominio = ctk.CTkEntry(
            input_frame,
            placeholder_text="ej: gmail.com",
            font=ctk.CTkFont(size=12),
            width=300
        )
        self.entry_dominio.pack(side="left", padx=10)
        
        # Modo DKIM
        label_dkim = ctk.CTkLabel(
            input_frame,
            text="Modo DKIM:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_dkim.pack(side="left", padx=10)
        
        self.var_dkim = tk.StringVar(value="exhaustivo")
        dkim_menu = ctk.CTkComboBox(
            input_frame,
            values=["exhaustivo", "selectivo", "eml"],
            variable=self.var_dkim,
            font=ctk.CTkFont(size=11),
            width=150
        )
        dkim_menu.pack(side="left", padx=10)
        
        # Botón de análisis
        btn_iniciar = ctk.CTkButton(
            input_frame,
            text="Iniciar Análisis",
            command=self.iniciar_analisis,
            fg_color="#00AA00",
            hover_color="#008800"
        )
        btn_iniciar.pack(side="left", padx=10)
        
        # Frame de resultados
        results_frame = ctk.CTkFrame(main_frame)
        results_frame.grid(row=2, column=0, columnspan=2, sticky="nsew", pady=10)
        results_frame.grid_rowconfigure(0, weight=0)
        results_frame.grid_rowconfigure(1, weight=1)
        results_frame.grid_columnconfigure(0, weight=1)
        
        label_resultados = ctk.CTkLabel(
            results_frame,
            text="Resultados:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_resultados.grid(row=0, column=0, sticky="nw", padx=0, pady=(0, 5))
        
        self.text_resultados = scrolledtext.ScrolledText(
            results_frame,
            width=100,
            height=20,
            bg="#2B2B2B",
            fg="#FFFFFF",
            font=("Courier", 10),
            state="disabled"
        )
        self.text_resultados.grid(row=1, column=0, sticky="nsew", pady=5)
        results_frame.grid_rowconfigure(1, weight=1)
        
        # Configurar tags de colores para el texto
        self.text_resultados.tag_config("success", foreground="#00FF00")  # Verde
        self.text_resultados.tag_config("error", foreground="#FF3333")    # Rojo
        self.text_resultados.tag_config("info", foreground="#00A8FF")     # Azul
        self.text_resultados.tag_config("warning", foreground="#FFD700")  # Amarillo
        self.text_resultados.tag_config("section", foreground="#FF69B4")  # Magenta
        self.text_resultados.tag_config("normal", foreground="#FFFFFF")   # Blanco
        
        # Frame de botones inferiores
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, sticky="ew", pady=10)
        
        btn_exportar = ctk.CTkButton(
            button_frame,
            text="Exportar Resultados",
            command=self.show_export_dialog,
            fg_color="#FF8800",
            hover_color="#DD6600"
        )
        btn_exportar.pack(side="left", padx=5)
        
        btn_volver = ctk.CTkButton(
            button_frame,
            text="Volver",
            command=self.show_main_menu,
            fg_color="#666666",
            hover_color="#444444"
        )
        btn_volver.pack(side="left", padx=5)
    
    def iniciar_analisis(self):
        """Iniciar análisis en un thread separado"""
        dominio = self.entry_dominio.get().strip().lower()
        
        if not dominio:
            messagebox.showerror("Error", "Por favor, introduce un dominio")
            return
        
        # Limpiar dominio
        dominio = dominio.replace("https://", "").replace("http://", "").replace("www.", "").split("/")[0]
        self.dominio_actual = dominio
        
        # Verificar si es modo eml y pedir archivo
        modo_dkim = self.var_dkim.get()
        archivo_eml = None
        selectores_elegidos = None
        
        if modo_dkim == "eml":
            archivo_eml = filedialog.askopenfilename(
                title="Selecciona un archivo .eml",
                filetypes=[("Email files", "*.eml"), ("All files", "*.*")],
                initialdir=os.path.join(os.path.dirname(__file__), "Correos")
            )
            if not archivo_eml:
                messagebox.showwarning("Advertencia", "No se seleccionó ningún archivo .eml")
                return
        
        elif modo_dkim == "selectivo":
            # Mostrar diálogo de selección de selectores
            selectores_elegidos = self.show_selector_selection_dialog()
            if selectores_elegidos is None:
                return
            if not selectores_elegidos:
                messagebox.showwarning("Advertencia", "No se seleccionó ningún selector")
                return
        
        # Iniciar análisis en thread separado
        thread = threading.Thread(target=self._perform_analysis, args=(dominio, archivo_eml, selectores_elegidos))
        thread.daemon = True
        thread.start()
    
    def show_selector_selection_dialog(self):
        """Mostrar diálogo para seleccionar selectores"""
        selectores = cargar_selectores()
        
        if not selectores:
            messagebox.showerror("Error", "No hay selectores disponibles")
            return None
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Selecciona Selectores DKIM")
        dialog.geometry("400x500")
        dialog.resizable(False, False)
        
        label = ctk.CTkLabel(
            dialog,
            text="Selectores disponibles:\n(Marca los que quieres probar)",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label.pack(pady=10, padx=10)
        
        # Frame con checkboxes
        checkbox_frame = ctk.CTkScrollableFrame(dialog, width=380, height=350)
        checkbox_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        checkbox_vars = {}
        for selector in selectores:
            var = tk.BooleanVar(value=False)
            checkbox_vars[selector] = var
            
            checkbox = ctk.CTkCheckBox(
                checkbox_frame,
                text=selector,
                variable=var,
                font=ctk.CTkFont(size=11)
            )
            checkbox.pack(anchor="w", pady=5, padx=10)
        
        # Botones
        button_frame = ctk.CTkFrame(dialog)
        button_frame.pack(pady=10, fill="x", padx=10)
        
        result = {'selectores': None, 'cancelled': False}
        
        def confirmar():
            selectores_seleccionados = [s for s, var in checkbox_vars.items() if var.get()]
            result['selectores'] = selectores_seleccionados
            dialog.destroy()
        
        def cancelar():
            result['cancelled'] = True
            dialog.destroy()
        
        btn_ok = ctk.CTkButton(
            button_frame,
            text="Confirmar",
            command=confirmar,
            fg_color="#00AA00",
            hover_color="#008800",
            width=150
        )
        btn_ok.pack(side="left", padx=5)
        
        btn_cancel = ctk.CTkButton(
            button_frame,
            text="Cancelar",
            command=cancelar,
            fg_color="#FF3333",
            hover_color="#CC0000",
            width=150
        )
        btn_cancel.pack(side="left", padx=5)
        
        dialog.wait_window()
        
        if result['cancelled']:
            return None
        
        return result['selectores']
    
    def _perform_analysis(self, dominio, archivo_eml=None, selectores_elegidos=None):
        """Realizar análisis (ejecutar en thread separado)"""
        self.add_colored_result("Iniciando análisis para: " + dominio + "\n", "info")
        self.add_result_text("="*60 + "\n")
        
        try:
            puntuacion = 0
            spf = None
            dmarc = None
            dkim = None
            mx = None
            tls = None
            modo = self.var_dkim.get()
            
            # SPF
            self.add_colored_result("\n[ --- SPF --- ]\n", "section")
            try:
                spf = analizar_spf(dominio)
                if spf:
                    self.add_colored_result("✓ SPF encontrado:\n", "success")
                    self.add_result_text(f"{spf}\n")
                    self.add_colored_result("\nInterpretación:\n", "info")
                    interpretaciones_spf = interpretar_spf(spf)
                    for interp in interpretaciones_spf:
                        self.add_result_text(f"  • {interp}\n")
                    puntuacion += 1
                else:
                    self.add_colored_result("✗ No se encontró SPF\n", "error")
            except Exception as e:
                self.add_colored_result(f"✗ Error en SPF: {str(e)}\n", "error")
            
            # DMARC
            self.add_colored_result("\n[ --- DMARC --- ]\n", "section")
            try:
                dmarc = analizar_dmarc(dominio)
                if dmarc:
                    self.add_colored_result("✓ DMARC encontrado:\n", "success")
                    self.add_result_text(f"{dmarc}\n")
                    self.add_colored_result("\nInterpretación:\n", "info")
                    interpretaciones_dmarc = interpretar_dmarc(dmarc)
                    for interp in interpretaciones_dmarc:
                        self.add_result_text(f"  • {interp}\n")
                    puntuacion += 1
                else:
                    self.add_colored_result("✗ No se encontró DMARC\n", "error")
            except Exception as e:
                self.add_colored_result(f"✗ Error en DMARC: {str(e)}\n", "error")
            
            # DKIM
            self.add_colored_result("\n[ --- DKIM --- ]\n", "section")
            try:
                dkim = None
                
                if modo == 'exhaustivo':
                    dkim = analizar_dkim_exhaustivo(dominio)
                    self.add_colored_result("Modo: Exhaustivo\n", "warning")
                elif modo == 'selectivo':
                    if selectores_elegidos:
                        dkim = analizar_dkim_exhaustivo(dominio, selectores=selectores_elegidos)
                        self.add_colored_result(f"Modo: Selectivo (probando {len(selectores_elegidos)} selectores)\n", "warning")
                    else:
                        self.add_colored_result("Modo: Selectivo - No se seleccionaron selectores\n", "error")
                elif modo == 'eml':
                    dkim = analizar_dkim_eml(dominio, ruta_eml=archivo_eml)
                    self.add_colored_result("Modo: Desde .eml\n", "warning")
                
                if dkim:
                    self.add_colored_result(f"✓ Registros DKIM encontrados:\n", "success")
                    for key in dkim:
                        self.add_result_text(f"  Selector: {key.get('selector')}\n")
                        self.add_result_text(f"  Registro: {key.get('registro')}\n")
                        interpretaciones_dkim = interpretar_dkim(key.get('registro'))
                        for interp in interpretaciones_dkim:
                            self.add_result_text(f"    • {interp}\n")
                    puntuacion += 1
                else:
                    self.add_colored_result("✗ No se encontraron registros DKIM\n", "error")
            except Exception as e:
                self.add_colored_result(f"✗ Error en DKIM: {str(e)}\n", "error")
            
            # MX
            self.add_colored_result("\n[ --- MX --- ]\n", "section")
            try:
                mx = analizar_mx(dominio)
                if mx:
                    self.add_colored_result("✓ Registros MX encontrados:\n", "success")
                    for servidor in mx:
                        self.add_result_text(f"  Prioridad: {servidor['prioridad']}\n")
                        self.add_result_text(f"  Servidor: {servidor['servidor']}\n")
                    puntuacion += 1
                else:
                    self.add_colored_result("✗ No se encontraron registros MX\n", "error")
            except Exception as e:
                self.add_colored_result(f"✗ Error en MX: {str(e)}\n", "error")
            
            # STARTTLS
            self.add_colored_result("\n[ --- STARTTLS --- ]\n", "section")
            try:
                tls, servidor = analizar_starttls(dominio)
                if tls:
                    self.add_colored_result(f"✓ Servidor: {servidor}\n", "success")
                    self.add_colored_result("✓ El servidor soporta STARTTLS\n", "success")
                    puntuacion += 1
                else:
                    if servidor:
                        self.add_result_text(f"Servidor: {servidor}\n")
                    self.add_colored_result("✗ El servidor NO soporta STARTTLS\n", "error")
            except Exception as e:
                self.add_colored_result(f"✗ Error en STARTTLS: {str(e)}\n", "error")
            
            # Puntuación final
            self.add_result_text("\n" + "="*60 + "\n")
            self.add_colored_result(f"PUNTUACIÓN FINAL: {puntuacion}/5\n", "info")
            
            clasificacion = {
                5: "Excelente",
                4: "Muy bueno",
                3: "Regular",
                2: "Bajo",
                0: "Crítico",
                1: "Crítico"
            }.get(puntuacion, "ERROR")
            
            if puntuacion >= 4:
                self.add_colored_result(f"Clasificación: {clasificacion}\n", "success")
            elif puntuacion >= 2:
                self.add_colored_result(f"Clasificación: {clasificacion}\n", "warning")
            else:
                self.add_colored_result(f"Clasificación: {clasificacion}\n", "error")
            
            # Guardar resultados
            self.resultados_analisis = {
                'dominio': dominio,
                'spf': spf,
                'dmarc': dmarc,
                'dkim': dkim,
                'mx': mx,
                'tls': tls,
                'puntuacion': puntuacion,
                'clasificacion': clasificacion,
                'modo': modo
            }
            
        except Exception as e:
            self.add_colored_result(f"\nError general: {str(e)}\n", "error")
    
    def add_result_text(self, text, tag="normal"):
        """Añadir texto a la caja de resultados de forma segura desde cualquier hilo."""
        if threading.current_thread() is threading.main_thread():
            self._append_result_text(text, tag)
        else:
            self.after(0, self._append_result_text, text, tag)

    def _append_result_text(self, text, tag="normal"):
        """Insertar texto en la caja de resultados desde el hilo principal."""
        self.text_resultados.config(state="normal")
        self.text_resultados.insert("end", text, tag)
        self.text_resultados.see("end")
        self.text_resultados.config(state="disabled")

    def add_colored_result(self, text, color_type="normal"):
        """Añadir texto coloreado a la caja de resultados"""
        self.add_result_text(text, tag=color_type)
    
    def show_export_dialog(self):
        """Mostrar diálogo de exportación"""
        if not self.resultados_analisis:
            messagebox.showwarning("Advertencia", "No hay resultados para exportar. Realiza un análisis primero.")
            return
        
        dialog = ctk.CTkToplevel(self)
        dialog.title("Exportar Resultados")
        dialog.geometry("400x300")
        dialog.resizable(False, False)
        
        label = ctk.CTkLabel(
            dialog,
            text="Selecciona el formato de exportación:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        label.pack(pady=20)
        
        def export_pdf():
            try:
                dominio = self.resultados_analisis['dominio']
                spf = self.resultados_analisis.get('spf')
                dmarc = self.resultados_analisis.get('dmarc')
                dkim = self.resultados_analisis.get('dkim')
                mx = self.resultados_analisis.get('mx')
                tls = self.resultados_analisis.get('tls')
                puntuacion = self.resultados_analisis.get('puntuacion')
                clasificacion = self.resultados_analisis.get('clasificacion')
                modo = self.resultados_analisis.get('modo')
                
                generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion, modo)
                messagebox.showinfo("Éxito", f"PDF generado: Informe_{dominio}_{modo}.pdf")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Error al generar PDF: {str(e)}")
        
        def export_csv():
            try:
                dominio = self.resultados_analisis['dominio']
                spf = self.resultados_analisis.get('spf')
                dmarc = self.resultados_analisis.get('dmarc')
                dkim = self.resultados_analisis.get('dkim')
                mx = self.resultados_analisis.get('mx')
                tls = self.resultados_analisis.get('tls')
                puntuacion = self.resultados_analisis.get('puntuacion')
                clasificacion = self.resultados_analisis.get('clasificacion')
                
                generar_csv(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion)
                messagebox.showinfo("Éxito", "Resultados exportados a historico_analisis.csv")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Error al generar CSV: {str(e)}")
        
        def export_both():
            try:
                dominio = self.resultados_analisis['dominio']
                spf = self.resultados_analisis.get('spf')
                dmarc = self.resultados_analisis.get('dmarc')
                dkim = self.resultados_analisis.get('dkim')
                mx = self.resultados_analisis.get('mx')
                tls = self.resultados_analisis.get('tls')
                puntuacion = self.resultados_analisis.get('puntuacion')
                clasificacion = self.resultados_analisis.get('clasificacion')
                modo = self.resultados_analisis.get('modo')
                
                generar_pdf(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion, modo)
                generar_csv(dominio, spf, dmarc, dkim, mx, tls, puntuacion, clasificacion)
                messagebox.showinfo("Éxito", f"PDF y CSV generados exitosamente")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Error al generar archivos: {str(e)}")
        
        btn_pdf = ctk.CTkButton(dialog, text="Exportar a PDF", command=export_pdf, width=300)
        btn_pdf.pack(pady=10)
        
        btn_csv = ctk.CTkButton(dialog, text="Exportar a CSV", command=export_csv, width=300)
        btn_csv.pack(pady=10)
        
        btn_both = ctk.CTkButton(dialog, text="Exportar Ambos", command=export_both, width=300)
        btn_both.pack(pady=10)
        
        btn_cancel = ctk.CTkButton(
            dialog,
            text="Cancelar",
            command=dialog.destroy,
            fg_color="#666666",
            hover_color="#444444"
        )
        btn_cancel.pack(pady=10)
    
    def show_selectores_screen(self):
        """Mostrar pantalla de gestión de selectores"""
        self.clear_window()
        
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        self.current_frame = main_frame
        
        # Título
        title_label = ctk.CTkLabel(
            main_frame,
            text="GESTIÓN DE SELECTORES DKIM",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#00A8FF"
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=20)
        
        # Frame de entrada
        input_frame = ctk.CTkFrame(main_frame)
        input_frame.grid(row=0, column=0, columnspan=3, sticky="ew", pady=10)
        
        label_selector = ctk.CTkLabel(
            input_frame,
            text="Nuevo selector:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_selector.pack(side="left", padx=10)
        
        self.entry_selector = ctk.CTkEntry(
            input_frame,
            placeholder_text="ej: selector1",
            font=ctk.CTkFont(size=12),
            width=300
        )
        self.entry_selector.pack(side="left", padx=10)
        
        btn_agregar = ctk.CTkButton(
            input_frame,
            text="Agregar",
            command=self.agregar_selector,
            fg_color="#00AA00",
            hover_color="#008800"
        )
        btn_agregar.pack(side="left", padx=5)
        
        # Frame de lista de selectores
        list_frame = ctk.CTkFrame(main_frame)
        list_frame.grid(row=1, column=0, columnspan=3, sticky="nsew", pady=10)
        list_frame.grid_rowconfigure(0, weight=0)
        list_frame.grid_rowconfigure(1, weight=1)
        list_frame.grid_columnconfigure(0, weight=1)
        
        label_lista = ctk.CTkLabel(
            list_frame,
            text="Selectores actuales:",
            font=ctk.CTkFont(size=12, weight="bold")
        )
        label_lista.grid(row=0, column=0, sticky="nw", padx=0, pady=(0, 5))
        
        self.listbox_selectores = tk.Listbox(
            list_frame,
            bg="#2B2B2B",
            fg="#FFFFFF",
            font=("Arial", 11),
            height=15,
            width=80
        )
        self.listbox_selectores.grid(row=1, column=0, sticky="nsew", pady=5)
        list_frame.grid_rowconfigure(1, weight=1)
        
        scrollbar = tk.Scrollbar(list_frame, command=self.listbox_selectores.yview)
        scrollbar.grid(row=1, column=1, sticky="ns")
        self.listbox_selectores.config(yscrollcommand=scrollbar.set)
        
        # Botones de control
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=3, sticky="ew", pady=10)
        
        btn_eliminar = ctk.CTkButton(
            button_frame,
            text="Eliminar Seleccionado",
            command=self.eliminar_selector,
            fg_color="#FF3333",
            hover_color="#CC0000"
        )
        btn_eliminar.pack(side="left", padx=5)
        
        btn_actualizar = ctk.CTkButton(
            button_frame,
            text="Actualizar Lista",
            command=self.actualizar_lista_selectores,
            fg_color="#FF8800",
            hover_color="#DD6600"
        )
        btn_actualizar.pack(side="left", padx=5)
        
        btn_volver = ctk.CTkButton(
            button_frame,
            text="Volver",
            command=self.show_main_menu,
            fg_color="#666666",
            hover_color="#444444"
        )
        btn_volver.pack(side="left", padx=5)
        
        # Cargar selectores
        self.actualizar_lista_selectores()
    
    def agregar_selector(self):
        """Agregar nuevo selector"""
        selector = self.entry_selector.get().strip().lower()
        
        if not selector:
            messagebox.showerror("Error", "Por favor, introduce un selector")
            return
        
        selectores = cargar_selectores()
        
        if selector in selectores:
            messagebox.showwarning("Advertencia", f"El selector '{selector}' ya existe")
            return
        
        selectores.append(selector)
        if guardar_selectores(selectores):
            messagebox.showinfo("Éxito", f"Selector '{selector}' agregado correctamente")
            self.entry_selector.delete(0, "end")
            self.actualizar_lista_selectores()
        else:
            messagebox.showerror("Error", "Error al guardar los selectores")
    
    def eliminar_selector(self):
        """Eliminar selector seleccionado"""
        try:
            indice = self.listbox_selectores.curselection()[0]
            selector_completo = self.listbox_selectores.get(indice)
            
            # Extraer solo el nombre del selector (sin el número y punto)
            selector = selector_completo.split(". ", 1)[1] if ". " in selector_completo else selector_completo
            
            selectores = cargar_selectores()
            if selector in selectores:
                selectores.remove(selector)
                
                if guardar_selectores(selectores):
                    messagebox.showinfo("Éxito", f"Selector '{selector}' eliminado correctamente")
                    self.actualizar_lista_selectores()
                else:
                    messagebox.showerror("Error", "Error al guardar los selectores")
            else:
                messagebox.showerror("Error", f"Selector '{selector}' no encontrado en la lista")
        except IndexError:
            messagebox.showerror("Error", "Por favor, selecciona un selector para eliminar")
    
    def actualizar_lista_selectores(self):
        """Actualizar la lista de selectores"""
        selectores = cargar_selectores()
        self.listbox_selectores.delete(0, "end")
        
        if selectores:
            for i, selector in enumerate(selectores, 1):
                self.listbox_selectores.insert("end", f"{i}. {selector}")
        else:
            self.listbox_selectores.insert("end", "No hay selectores registrados")


def main():
    app = AppGUI()
    app.mainloop()


if __name__ == "__main__":
    main()
