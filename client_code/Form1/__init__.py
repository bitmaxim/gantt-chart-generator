from ._anvil_designer import Form1Template
from anvil import *
import anvil.server


class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.
    media_obj = anvil.server.call('gen_gantt')
    self.image_1.source = media_obj
    self.download_link.url = media_obj

  def download_link_click(self, **event_args):
    """This method is called when the link is clicked"""
    pass
