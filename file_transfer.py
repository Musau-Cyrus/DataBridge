import shutil
import os
from tkinter import Tk, filedialog

def transfer_file():
    # Hide the main tkinter window
    root = Tk()
    root.withdraw()

    try:
        # Select source file
        source_file = filedialog.askopenfilename(title="Select source file:")
        if not source_file:
            print("No file selected")
            return
        
        # Select destination folder
        destination_folder = filedialog.askdirectory(title="Select destination folder:")
        if not destination_folder:
            print("No destination folder selected")
            return
        
        # Copy file to destination
        shutil.copy2(source_file, destination_folder)
        filename = os.path.basename(source_file)
        print(f"File '{filename}' successfully transferred to '{destination_folder}'!")
        
    except Exception as e:
        print(f"Error during file transfer: {e}")
    finally:
        root.destroy()

if __name__ == "__main__":
    transfer_file()