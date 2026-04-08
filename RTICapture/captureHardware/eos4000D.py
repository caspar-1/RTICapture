import gphoto2 as gp
import os
import subprocess
import locale
import logging
import time



class EOS4000D:
    def __init__(self):
        self.camera = None
        self.delete_after_capture: bool = False  

    def connect(self):
        is_connected=False
        try:
            subprocess.run(['pkill', '-f', 'gphoto2'])
            locale.setlocale(locale.LC_ALL, '')
            logging.basicConfig( format='%(levelname)s: %(name)s: %(message)s', level=logging.WARNING)
            callback_obj = gp.check_result(gp.use_python_logging())
            self.camera = gp.Camera()
            self.camera.init()
            typ,data = self.camera.wait_for_event(200)
           
            is_connected=True
        except Exception as e:
            logging.error(f"Failed to connect to camera: {e}")
            self.camera=None

        return is_connected

    def capture_image(self,imgPath):
        if not self.camera:
            raise Exception("Camera not connected")
        
        t=time.time()
        ts=time.strftime('%H%M%S-%d%m%Y', time.localtime(t))
        logging.debug('Capturing image...')
        file_path = self.camera.capture(gp.GP_CAPTURE_IMAGE)
        logging.debug('Image taken: ', file_path.folder, file_path.name)
        head,tail=os.path.splitext(file_path.name)
        file_name = head + '_' + ts + tail

        target = os.path.join(imgPath, file_name) # Change path
        logging.debug('Downloading to: ', target)
        camera_file = self.camera.file_get(
            file_path.folder, file_path.name, gp.GP_FILE_TYPE_NORMAL)
        camera_file.save(target)
        if self.delete_after_capture:
            self.camera.file_delete(file_path.folder,file_path.name)
        return target

    def disconnect(self):
        if self.camera:
            self.camera.exit()
            self.camera = None
            logging.debug('Camera disconnected')


if __name__ == "__main__":
    camera = EOS4000D()
    try:
        camera.connect()
        camera.capture_image('./images')
    finally:
        camera.disconnect()