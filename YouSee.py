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
            self.root.iconbitmap("favicon.ico")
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
        url_frame = ttk.LabelFrame(main_frame, text="URL Input", padding=10)
        url_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(url_frame, text="YouTube URL:").pack(anchor=tk.W, pady=(0, 5))
        self.url_entry = ttk.Entry(url_frame, width=80)
        self.url_entry.pack(fill=tk.X, pady=(0, 10))
        self.url_entry.bind("<Control-v>", self.paste_url)
        
        # Options Section
        options_frame = ttk.LabelFrame(main_frame, text="Download Options", padding=10)
        options_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Content type
        content_frame = ttk.Frame(options_frame)
        content_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(content_frame, text="Content Type:").pack(side=tk.LEFT, padx=(0, 10))
        self.content_var = tk.StringVar(value="single")
        ttk.Radiobutton(content_frame, text="Single Video/Song", variable=self.content_var, 
                       value="single").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(content_frame, text="Playlist", variable=self.content_var, 
                       value="playlist").pack(side=tk.LEFT)
        
        # Format type
        format_frame = ttk.Frame(options_frame)
        format_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(format_frame, text="Format:").pack(side=tk.LEFT, padx=(0, 10))
        self.format_var = tk.StringVar(value="mp4")
        ttk.Radiobutton(format_frame, text="MP4 (Video)", variable=self.format_var, 
                       value="mp4").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(format_frame, text="MP3 (Audio)", variable=self.format_var, 
                       value="mp3").pack(side=tk.LEFT, padx=(0, 15))
        ttk.Radiobutton(format_frame, text="Best Quality", variable=self.format_var, 
                       value="best").pack(side=tk.LEFT)
        
        # Download path
        path_frame = ttk.Frame(options_frame)
        path_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(path_frame, text="Save to:").pack(side=tk.LEFT, padx=(0, 10))
        self.path_var = tk.StringVar(value=str(self.download_path))
        path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=60)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        browse_btn = ttk.Button(path_frame, text="Browse", command=self.browse_folder)
        browse_btn.pack(side=tk.LEFT)
        
        # Quality preference
        quality_frame = ttk.Frame(options_frame)
        quality_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(quality_frame, text="Quality:").pack(side=tk.LEFT, padx=(0, 10))
        self.quality_var = tk.StringVar(value="720")
        ttk.Combobox(quality_frame, textvariable=self.quality_var, 
                    values=["360p", "480p", "720p", "1080p", "Max"], state="readonly", width=15).pack(side=tk.LEFT)
        
        # Additional options
        self.subtitles_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(quality_frame, text="Download Subtitles", 
                       variable=self.subtitles_var).pack(side=tk.LEFT, padx=(20, 0))
        
        # Progress Section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding=10)
        progress_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                            maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))
        
        self.progress_label = ttk.Label(progress_frame, text="Ready to download")
        self.progress_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Log/Status
        log_label = ttk.Label(progress_frame, text="Download Log:")
        log_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.log_text = scrolledtext.ScrolledText(progress_frame, height=8, width=80, 
                                                  wrap=tk.WORD, font=("Courier", 9))
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Buttons Section
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.download_btn = ttk.Button(button_frame, text="⬇️  Download", 
                                       command=self.start_download)
        self.download_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.open_folder_btn = ttk.Button(button_frame, text="📁 Open Folder", 
                                          command=self.open_downloads_folder)
        self.open_folder_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(button_frame, text="🗑️  Clear Log", 
                              command=self.clear_log)
        clear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        about_btn = ttk.Button(button_frame, text="ℹ️  About", 
                              command=self.show_about)
        about_btn.pack(side=tk.LEFT)
    
    def paste_url(self, event=None):
        """Paste URL from clipboard"""
        try:
            clipboard = self.root.clipboard_get()
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, clipboard)
        except:
            messagebox.showerror("Error", "Could not access clipboard")
    
    def browse_folder(self):
        """Browse for download folder"""
        folder = filedialog.askdirectory(title="Select Download Folder")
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
            messagebox.showerror("Error", f"Folder does not exist: {download_path}")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """YouSee - YouTube Downloader
Version 1.0

A modern, user-friendly YouTube downloader.

Features:
• Download single videos or playlists
• MP4, MP3, or best quality formats
• Subtitle download support
• Quality selection
• Download history

Powered by yt-dlp
© 2026"""
        messagebox.showinfo("About YouSee", about_text)
    
    def start_download(self):
        """Start download in separate thread"""
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Warning", "Please enter a YouTube URL")
            return
        
        if not url.startswith(("http://", "https://")):
            messagebox.showerror("Error", "Invalid URL format")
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
            self.add_log("Starting download...")
            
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
                self.add_log("Mode: Single video/song")
            else:
                ydl_opts['yesplaylist'] = True
                self.add_log("Mode: Playlist")
            
            # Format
            format_choice = self.format_var.get()
            if format_choice == 'mp4':
                ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
                self.add_log("Format: MP4 (Video)")
            elif format_choice == 'mp3':
                ydl_opts['format'] = 'bestaudio/best'
                ydl_opts['postprocessors'] = [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }]
                self.add_log("Format: MP3 (Audio)")
            else:
                ydl_opts['format'] = 'best'
                self.add_log("Format: Best Quality")
            
            # Subtitles
            if self.subtitles_var.get():
                ydl_opts['writesubtitles'] = True
                ydl_opts['allsubtitles'] = True
                self.add_log("Subtitles: Enabled")
            
            # Download
            self.progress_label.config(text="Downloading... Please wait")
            
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get('title', 'Unknown')
                self.add_log(f"✓ Successfully downloaded: {title}")
            
            self.progress_label.config(text="Download completed successfully!")
            messagebox.showinfo("Success", "Download completed successfully!")
            
        except Exception as e:
            error_msg = str(e)
            self.add_log(f"✗ Error: {error_msg}")
            messagebox.showerror("Download Error", f"An error occurred:\n\n{error_msg}")
            self.progress_label.config(text="Download failed")
        
        finally:
            self.is_downloading = False
            self.download_btn.config(state=tk.NORMAL)
            self.progress_var.set(0)
    
    def on_closing(self):
        """Handle window closing"""
        if self.is_downloading:
            if messagebox.askyesno("Warning", "Download in progress. Close anyway?"):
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
