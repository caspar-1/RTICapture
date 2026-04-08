import  wx
import os
from RTICapture.captureHardware.eos4000D import EOS4000D
from RTICapture.captureHardware.captureDevice import CapatureBase


class MainWindow(wx.Frame):
    def __init__(self, parent, title,size):
        super(MainWindow, self).__init__(parent, title=title, size=size)
        panel = wx.Panel(self)
        self.is_connected=False
        self.captureFolderPath=None

        toolbar = self.CreateToolBar(wx.TB_HORIZONTAL | wx.TB_TEXT)
        save_tool = toolbar.AddTool(wx.ID_ANY, 'Save', wx.ArtProvider.GetBitmap(wx.ART_FILE_SAVE))
        settings_tool = toolbar.AddTool(wx.ID_ANY, 'Settings', wx.ArtProvider.GetBitmap(wx.ART_HELP_SETTINGS))
        toolbar.Realize()
        self.statusbar = self.CreateStatusBar(1)
        self.statusbar.SetStatusText("Welcome to RTI Capture! Please connect to your camera and select a folder to save images.")

        self.image = wx.StaticBitmap(self, wx.ID_ANY,size=(500,500))
        self.captureDevice: CapatureBase = EOS4000D()
        
        self.snap_btn=wx.Button(self, label="Snap")
        
        self.snap_btn.Disable()  
        
        self.connect_btn=wx.Button(self, label="Connect")
        

        hsizer = wx.BoxSizer(wx.HORIZONTAL)
        vsizer = wx.BoxSizer(wx.VERTICAL)
        hsizer.Add(self.image, 1, wx.EXPAND | wx.ALL, 5)
        hsizer.Add(vsizer)
        vsizer.Add(self.snap_btn)
        vsizer.Add(self.connect_btn)
        self.SetSizerAndFit(hsizer)


        self.snap_btn.Bind(wx.EVT_BUTTON, self.on_snap)
        self.connect_btn.Bind(wx.EVT_BUTTON, self.on_connect)
        self.Bind(wx.EVT_TOOL, self.OnSave, save_tool)
        self.Bind(wx.EVT_TOOL, self.OnSettings, settings_tool)
        self.Bind(wx.EVT_SIZE, self.OnSize)


    def update_image(self, img_path):
        img=wx.Image(img_path, wx.BITMAP_TYPE_ANY).ConvertToBitmap()
        wx.Bitmap.Rescale(img, (500,500))  
        self.image.SetBitmap(img)

    def on_snap(self, event):
        if self.captureFolderPath is None:
            wx.MessageBox("Please select a folder to save images first.", "Error", wx.OK | wx.ICON_ERROR)
            return
        imgPath = self.captureDevice.capture_image(self.captureFolderPath)
        self.update_image(imgPath)

    def on_connect(self, event):
        if self.is_connected==False:
            if self.captureDevice.connect()==False:
                wx.MessageBox("Failed to connect to the camera.", "Error", wx.OK | wx.ICON_ERROR)
                return  
            
            self.is_connected=True
            self.connect_btn.SetLabel("Disconnect")
            self.snap_btn.Enable()  
        else:
            self.captureDevice.disconnect()
            self.is_connected=False
            self.connect_btn.SetLabel("Connect")
            self.snap_btn.Disable()  

    def OnSave(self, event):
        if self.captureFolderPath is not None:
            initialPath = self.captureFolderPath
        else:            
            initialPath = os.path.expanduser("~")

        with wx.DirDialog(self, "select directory to save images", initialPath,
                    wx.DD_DEFAULT_STYLE ) as dirDialog:
            if dirDialog.ShowModal() == wx.ID_CANCEL:
                return  
            self.captureFolderPath = dirDialog.GetPath()  
        
            self.statusbar.SetStatusText(f"Selected folder: {self.captureFolderPath}") 

    def OnSettings(self, event):
       pass


    def OnSize(self, event):
        event.Skip()  
        if self.image.GetBitmap():
            img = self.image.GetBitmap()
            new_size = self.image.GetSize()
            wx.Bitmap.Rescale(img, new_size)  
            self.image.SetBitmap(img)
            

def main():
    app = wx.App() 
    window = MainWindow(None, title = "RTI Capture", size = (800,600)) 
    panel = wx.Panel(window) 
    window.Show(True) 
    app.MainLoop()




if __name__ == "__main__":
    main()