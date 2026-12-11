import customtkinter as ctk

# Configure global theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class DangerousWritingApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("The Most Dangerous Writing App")
        self.geometry("900x700")

        # Game Settings
        self.max_time = 5.0
        self.time_left = self.max_time
        self.timer_running = False

        self.setup_ui()

    def setup_ui(self):
        # Configure layout
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Header Text
        self.header = ctk.CTkLabel(
            self,
            text="Start typing. If you stop for 5 seconds, you lose everything.",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#94a3b8"
        )
        self.header.grid(row=0, column=0, pady=(30, 10))

        # Visual Countdown Bar
        self.progress = ctk.CTkProgressBar(self, height=12, fg_color="#334155", progress_color="#334155")
        self.progress.grid(row=1, column=0, sticky="ew", padx=40, pady=(0, 20))
        self.progress.set(1.0)

        # Main Text Editor
        self.textbox = ctk.CTkTextbox(
            self,
            font=ctk.CTkFont(family="Georgia", size=20),
            wrap="word",
            fg_color="#1e293b",
            text_color="#f8fafc",
            border_width=2,
            border_color="#334155"
        )
        self.textbox.grid(row=2, column=0, sticky="nsew", padx=40, pady=(0, 40))

        # Bind ANY key press to reset the timer
        self.textbox.bind("<KeyPress>", self.reset_timer)

    def reset_timer(self, event=None):
        # Ignore modifier keys (like Shift/Ctrl) so the user actually has to type
        if event and event.keysym in ["Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R"]:
            return

        # Reset time and visuals
        self.time_left = self.max_time
        self.progress.set(1.0)
        self.progress.configure(progress_color="#22c55e")  # Green
        self.header.configure(text="Keep going...", text_color="#22c55e")
        self.textbox.configure(border_color="#22c55e")

        # Start the background loop if it isn't already running
        if not self.timer_running:
            self.timer_running = True
            self.countdown()

    def countdown(self):
        if self.time_left > 0:
            # Decrease time by 0.1 seconds
            self.time_left -= 0.1

            # Update the progress bar fraction
            fraction = max(0.0, self.time_left / self.max_time)
            self.progress.set(fraction)

            # Dynamic Danger Colors
            if self.time_left < 2.0:
                self.progress.configure(progress_color="#ef4444")  # Red
                self.header.configure(text="Don't stop!!", text_color="#ef4444")
                self.textbox.configure(border_color="#ef4444")
            elif self.time_left < 3.5:
                self.progress.configure(progress_color="#eab308")  # Yellow
                self.header.configure(text="Keep typing...", text_color="#eab308")
                self.textbox.configure(border_color="#eab308")

            # Call this function again in 100 milliseconds
            self.after(100, self.countdown)
        else:
            # TRIGGER THE PUNISHMENT
            self.textbox.delete("1.0", "end")
            self.timer_running = False

            # Reset UI to failed state
            self.progress.set(1.0)
            self.progress.configure(progress_color="#334155")
            self.textbox.configure(border_color="#334155")
            self.header.configure(text="You stopped! Everything was deleted. Try again.", text_color="#ef4444")


if __name__ == "__main__":
    app = DangerousWritingApp()
    app.mainloop()