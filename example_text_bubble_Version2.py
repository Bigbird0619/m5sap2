"""
Example showing text bubble from file
ファイルからテキストを読み取って吹き出しに表示する例
"""

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QPushButton, QLabel, QTextEdit, QHBoxLayout, 
                               QFileDialog, QMessageBox)
from PySide6.QtCore import QTimer
import sys
import os

from m5avatar import Avatar, SimpleFace , Expression
from m5avatar.canvas import AvatarCanvas


class TextBubbleDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("M5Avatar - Text Bubble from File")
        self.setGeometry(100, 100, 700, 600)
        
        # Create avatar
        self.avatar = Avatar(SimpleFace ())
        
        # Text lines from file
        self.text_lines = []
        self.current_line_index = 0
        
        # Setup UI
        self.setup_ui()
        
        # Auto-play timer
        self.auto_play_timer = QTimer()
        self.auto_play_timer.timeout.connect(self.show_next_line)
        
        # Start avatar
        self.avatar.start()
        
        # Try to load test.txt automatically
        self.load_default_file()
        
    def setup_ui(self):
        """Setup user interface"""
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # Canvas
        self.canvas = AvatarCanvas(self.avatar, 400, 300)
        layout.addWidget(self.canvas)
        
        # Current text label
        self.current_text_label = QLabel("現在のテキスト: (なし)")
        self.current_text_label.setStyleSheet(
            "QLabel { font-size: 14px; font-weight: bold; color: #0066cc; padding: 10px; }"
        )
        self.current_text_label.setWordWrap(True)
        layout.addWidget(self.current_text_label)
        
        # File info
        self.file_info_label = QLabel("ファイル: 未読込")
        self.file_info_label.setStyleSheet("QLabel { color: #666666; }")
        layout.addWidget(self.file_info_label)
        
        # Text preview
        preview_label = QLabel("テキストプレビュー:")
        layout.addWidget(preview_label)
        
        self.text_preview = QTextEdit()
        self.text_preview.setReadOnly(True)
        self.text_preview.setMaximumHeight(100)
        layout.addWidget(self.text_preview)
        
        # Control buttons
        btn_layout1 = QHBoxLayout()
        
        load_btn = QPushButton("📁 ファイルを開く")
        load_btn.clicked.connect(self.load_file)
        btn_layout1.addWidget(load_btn)
        
        reload_btn = QPushButton("🔄 test.txt を再読込")
        reload_btn.clicked.connect(self.load_default_file)
        btn_layout1.addWidget(reload_btn)
        
        layout.addLayout(btn_layout1)
        
        # Playback controls
        btn_layout2 = QHBoxLayout()
        
        self.prev_btn = QPushButton("⏮ 前へ")
        self.prev_btn.clicked.connect(self.show_previous_line)
        self.prev_btn.setEnabled(False)
        btn_layout2.addWidget(self.prev_btn)
        
        self.next_btn = QPushButton("次へ ⏭")
        self.next_btn.clicked.connect(self.show_next_line)
        self.next_btn.setEnabled(False)
        btn_layout2.addWidget(self.next_btn)
        
        self.auto_play_btn = QPushButton("▶ 自動再生")
        self.auto_play_btn.clicked.connect(self.toggle_auto_play)
        self.auto_play_btn.setEnabled(False)
        btn_layout2.addWidget(self.auto_play_btn)
        
        clear_btn = QPushButton("🗑 クリア")
        clear_btn.clicked.connect(self.clear_text)
        btn_layout2.addWidget(clear_btn)
        
        layout.addLayout(btn_layout2)
        
        # Status
        self.status_label = QLabel("準備完了")
        self.status_label.setStyleSheet("QLabel { color: #666666; font-size: 12px; }")
        layout.addWidget(self.status_label)
        
    def load_default_file(self):
        """Load test.txt from current directory"""
        file_path = "test.txt"
        if os.path.exists(file_path):
            self.load_text_file(file_path)
        else:
            self.status_label.setText("❌ test.txt が見つかりません")
            QMessageBox.warning(
                self,
                "ファイルが見つかりません",
                "test.txt がカレントディレクトリに存在しません。\n"
                "「ファイルを開く」ボタンから選択してください。"
            )
    
    def load_file(self):
        """Open file dialog and load text file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "テキストファイルを選択",
            "",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            self.load_text_file(file_path)
    
    def load_text_file(self, file_path):
        """Load text from file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Split into lines and remove empty lines
            self.text_lines = [line.strip() for line in content.split('\n') if line.strip()]
            
            if not self.text_lines:
                QMessageBox.warning(self, "警告", "ファイルにテキストがありません")
                return
            
            # Reset index
            self.current_line_index = 0
            
            # Update UI
            self.text_preview.setPlainText(content)
            self.file_info_label.setText(f"ファイル: {os.path.basename(file_path)} ({len(self.text_lines)} 行)")
            self.status_label.setText(f"✅ {len(self.text_lines)} 行のテキストを読み込みました")
            
            # Enable buttons
            self.prev_btn.setEnabled(True)
            self.next_btn.setEnabled(True)
            self.auto_play_btn.setEnabled(True)
            
            # Show first line
            self.show_current_line()
            
            print(f"Loaded {len(self.text_lines)} lines from {file_path}")
            
        except Exception as e:
            QMessageBox.critical(self, "エラー", f"ファイルの読み込みに失敗しました:\n{str(e)}")
            self.status_label.setText(f"❌ エラー: {str(e)}")
    
    def show_current_line(self):
        """Display current line in bubble"""
        if 0 <= self.current_line_index < len(self.text_lines):
            text = self.text_lines[self.current_line_index]
            self.avatar.set_speech_text(text)
            self.current_text_label.setText(f"現在のテキスト ({self.current_line_index + 1}/{len(self.text_lines)}): {text}")
            self.status_label.setText(f"表示中: {self.current_line_index + 1}/{len(self.text_lines)}")
            print(f"Showing line {self.current_line_index + 1}: {text}")
    
    def show_next_line(self):
        """Show next line"""
        if self.text_lines:
            self.current_line_index = (self.current_line_index + 1) % len(self.text_lines)
            self.show_current_line()
    
    def show_previous_line(self):
        """Show previous line"""
        if self.text_lines:
            self.current_line_index = (self.current_line_index - 1) % len(self.text_lines)
            self.show_current_line()
    
    def toggle_auto_play(self):
        """Toggle auto play"""
        if self.auto_play_timer.isActive():
            self.auto_play_timer.stop()
            self.auto_play_btn.setText("▶ 自動再生")
            self.status_label.setText("⏸ 自動再生を停止しました")
        else:
            self.auto_play_timer.start(3000)  # 3 seconds interval
            self.auto_play_btn.setText("⏸ 停止")
            self.status_label.setText("▶ 自動再生中 (3秒間隔)")
    
    def clear_text(self):
        """Clear speech text"""
        self.avatar.set_speech_text("")
        self.current_text_label.setText("現在のテキスト: (なし)")
        self.status_label.setText("テキストをクリアしました")


def main():
    app = QApplication(sys.argv)
    window = TextBubbleDemo()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()