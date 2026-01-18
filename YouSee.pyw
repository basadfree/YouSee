import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
import os
from pathlib import Path
from datetime import datetime
import json
from yt_dlp import YoutubeDL
import ctypes


class YouSeeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouSee - YouTube Downloader")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Set icon (if available)
        try:
            icon_path = Path(__file__).parent / "icon.ico"
            if icon_path.exists():
                self.root.iconbitmap(str(icon_path))
        except:
            pass
        
        # Configure style
        self.setup_styles()
        
        # Download path
        self.download_path = Path("Downloads")
        self.download_path.mkdir(exist_ok=True)
        
        # Settings file
        self.settings_file = Path("yousee_settings.json")
        self.settings = self.load_settings()
        
        # Download thread
        self.download_thread = None
        self.is_downloading = False
        
        # Create UI
        self.create_widgets()
        
        # Bind close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        bg_color = "#f0f0f0"
        primary_color = "#FF0000"  # YouTube red
        
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), background=bg_color)
        style.configure("Subtitle.TLabel", font=("Segoe UI", 10), background=bg_color)
        style.configure("TLabel", font=("Segoe UI", 9), background=bg_color)
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
    
    def load_settings(self):
        """Load saved settings"""
        if self.settings_file.exists():
            try:
                with open(self.settings_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_settings(self):
        """Save current settings"""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def create_widgets(self):
        """Create UI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text="🎬 YouSee", style="Title.TLabel")
        title_label.pack(side=tk.LEFT)
        
        subtitle = ttk.Label(header_frame, text="YouTube Downloader", style="Subtitle.TLabel")
        subtitle.pack(side=tk.LEFT, padx=(10, 0))
        
        # URL Input Section
        url_frame = ttk.LabelFrame(main_frame, text="הכנסת קישור", padding=10)
        url_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(url_frame, text="קישור YouTube:").pack(anchor=tk.W, pady=(0, 5))
        self.url_entry = ttk.Entry(url_frame, width=80)
        self.url_entry.pack(fill=tk.X, pady=(0, 10))
        self.url_entry.bind("<Control-v>", self.paste_url)
        
        # Options Section
        options_frame = ttk.LabelFrame(main_frame, text="אפשרויות הורדה", padding=10)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Content type
        content_frame = ttk.Frame(options_frame)
        content_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(content_frame, text="סוג תוכן:").pack(side=tk.LEFT, padx=(0, 10))
        self.content_var = tk.StringVar(value="single")
        ttk.Radiobutton(content_frame, text="וידאו/שיר בודד", variable=self.content_var, 
                       value="single").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(content_frame, text="פלייליסט", variable=self.content_var, 
                       value="playlist").pack(side=tk.LEFT)
        
        # Format type
        format_frame = ttk.Frame(options_frame)
        format_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(format_frame, text="פורמט:").pack(side=tk.LEFT, padx=(0, 10))
        self.format_var = tk.StringVar(value="mp4")
        ttk.Radiobutton(format_frame, text="MP4 (וידאו)", variable=self.format_var, 
                       value="mp4").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(format_frame, text="MP3 (אודיו)", variable=self.format_var, 
                       value="mp3").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(format_frame, text="כי הטובה ביותר", variable=self.format_var, 
                       value="best").pack(side=tk.LEFT)
        
        # Download path
        path_frame = ttk.Frame(options_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(path_frame, text="שמור ב:").pack(side=tk.LEFT, padx=(0, 10))
        self.path_var = tk.StringVar(value=str(self.download_path))
        path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=60)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        browse_btn = ttk.Button(path_frame, text="עיון", command=self.browse_folder)
        browse_btn.pack(side=tk.LEFT)
        
        # Quality preference
        quality_frame = ttk.Frame(options_frame)
        quality_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(quality_frame, text="איכות:").pack(side=tk.LEFT, padx=(0, 10))
        self.quality_var = tk.StringVar(value="720")
        ttk.Combobox(quality_frame, textvariable=self.quality_var, 
                    values=["360p", "480p", "720p", "1080p", "מקסימום"], state="readonly", width=15).pack(side=tk.LEFT)
        
        # Additional options
        self.subtitles_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(quality_frame, text="הורדת כתוביות", 
                       variable=self.subtitles_var).pack(side=tk.LEFT, padx=(20, 0))
        
        # Progress Section
        progress_frame = ttk.LabelFrame(main_frame, text="התקדמות", padding=10)
        progress_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                            maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))
        
        self.progress_label = ttk.Label(progress_frame, text="מוכן להורדה")
        self.progress_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Log/Status
        log_label = ttk.Label(progress_frame, text="יומן הורדה:")
        log_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.log_text = scrolledtext.ScrolledText(progress_frame, height=8, width=80, 
                                                  wrap=tk.WORD, font=("Courier", 9))
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Buttons Section
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.download_btn = ttk.Button(button_frame, text="⬇️  הורדה", 
                                       command=self.start_download)
        self.download_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.open_folder_btn = ttk.Button(button_frame, text="📁 פתח תיקייה", 
                                          command=self.open_downloads_folder)
        self.open_folder_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(button_frame, text="🗑️  נקה יומן", 
                              command=self.clear_log)
        clear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        about_btn = ttk.Button(button_frame, text="ℹ️  אודות", 
                              command=self.show_about)
        about_btn.pack(side=tk.LEFT)
    
    def paste_url(self, event=None):
        """Paste URL from clipboard"""
        try:
            clipboard = self.root.clipboard_get()
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, clipboard)
        except:
            messagebox.showerror("שגיאה", "לא היתה אפשרות לגשת ללוח העריכה")
    
    def browse_folder(self):
        """Browse for download folder"""
        folder = filedialog.askdirectory(title="בחר תיקיית הורדה")
        if folder:
            self.path_var.set(folder)
    
    def add_log(self, message):
        """Add message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.root.update()
    
    def clear_log(self):
        """Clear log"""
        self.log_text.delete(1.0, tk.END)
    
    def open_downloads_folder(self):
        """Open downloads folder in explorer"""
        download_path = Path(self.path_var.get())
        if download_path.exists():
            os.startfile(str(download_path))
        else:
            messagebox.showerror("שגיאה", f"התיקייה לא קיימת: {download_path}")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """YouSee - YouTube Downloader
גרסה 1.0

מנהל הורדות יוטיוב מודרני וידידותי.

תכונות:
• הורדת וידאוים בודדים או פלייליסטים
• פורמטים MP4, MP3 או איכות מקסימלית
• תמיכה בהורדת כתוביות
• בחירת איכות
• יומן הורדה

מופעל על ידי yt-dlp
© 2026"""
        messagebox.showinfo("אודות YouSee", about_text)
    
    def start_download(self):
        """Start download in separate thread"""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("אזהרה", "אנא הכנס קישור YouTube")
            return
        
        if not url.startswith(("http://", "https://")):
            messagebox.showerror("שגיאה", "פורמט קישור לא תקין")
            return
        
        self.is_downloading = True
        self.download_btn.config(state=tk.DISABLED)
        self.clear_log()
        
        self.download_thread = threading.Thread(target=self.download_video, args=(url,))
        self.download_thread.daemon = True
        self.download_thread.start()
    
    def download_video(self, url):
        """Download video"""
        try:
            self.add_log("התחלת הורדה...")
            
            download_path = Path(self.path_var.get())
            download_path.mkdir(parents=True, exist_ok=True)
            
            # Build ydl options
            ydl_opts = {
                'outtmpl': str(download_path / '%(title)s.%(ext)s'),
                'ignoreerrors': True,
                'nocheckcertificate': True,
                'restrictfilenames': True,
                'quiet': False,
                'no_warnings': False,
            }
            
            # Content type
            if self.content_var.get() == "single":
                ydl_opts['noplaylist'] = True
                self.add_log("מצב: וידאו/שיר בודד")
            else:
                ydl_opts['yesplaylist'] = True
                self.add_log("מצב: פלייליסט")
            
            # Format
            format_choice = self.format_var.get()
            if format_choice == 'mp4':
                ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                self.add_log("פורמט: MP4 (וידאו)")
            elif format_choice == 'mp3':
                ydl_opts['format'] = 'bestaudio/best'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
                self.add_log("פורמט: MP3 (אודיו)")
            else:
                ydl_opts['format'] = 'best'
                self.add_log("פורמט: איכות מקסימלית")
            
            # Subtitles
            if self.subtitles_var.get():
                ydl_opts['writesubtitles'] = True
                ydl_opts['allsubtitles'] = True
                self.add_log("כתוביות: מופעלות")
            
            # Download
            self.progress_label.config(text="מתבצעת הורדה... אנא המתן")
            
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get('title', 'לא ידוע')
                self.add_log(f"✓ הורדה בוצעה בהצלחה: {title}")
            
            self.progress_label.config(text="ההורדה הושלמה בהצלחה!")
            messagebox.showinfo("הצלחה", "ההורדה הושלמה בהצלחה!")
            
        except Exception as e:
            error_msg = str(e)
            self.add_log(f"✗ שגיאה: {error_msg}")
            messagebox.showerror("שגיאת הורדה", f"התרחשה שגיאה:\n\n{error_msg}")
            self.progress_label.config(text="ההורדה נכשלה")
        
        finally:
            self.is_downloading = False
            self.download_btn.config(state=tk.NORMAL)
            self.progress_var.set(0)
    
    def on_closing(self):
        """Handle window closing"""
        if self.is_downloading:
            if messagebox.askyesno("אזהרה", "הורדה בתהליך. סגור בכל זאת?"):
                self.root.destroy()
        else:
            self.save_settings()
            self.root.destroy()


def main():
    """Main entry point"""
    root = tk.Tk()
    app = YouSeeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
