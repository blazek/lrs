# -*- coding: utf-8 -*-
"""
/***************************************************************************
 LrsPlugin
                                 A QGIS plugin
 Linear reference system builder and editor
                              -------------------
        begin                : 2013-10-02
        copyright            : (C) 2013 by Radim Blažek
        email                : radim.blazek@gmail.com
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""
import os.path

from qgis.PyQt.QtCore import Qt, QCoreApplication, QTranslator
from qgis.PyQt.QtGui import QIcon
try:
    from qgis.PyQt.QtGui import QAction  # Qt6 (QGIS 4)
except ImportError:
    from qgis.PyQt.QtWidgets import QAction  # Qt5 (QGIS 3)
from qgis.core import QgsSettings

from .ui.lrsdockwidget import LrsDockWidget


class LrsPlugin:
    def __init__(self, iface):
        #debug("LrsPlugin.__init__")
        self.iface = iface
        # initialize plugin directory
        self.plugin_dir = os.path.dirname(__file__)
        # initialize locale
        self.translator = None
        locale = (QgsSettings().value("locale/userLocale", "") or "")[0:2]
        localePath = os.path.join(self.plugin_dir, 'i18n', 'lrsplugin_{}.qm'.format(locale))

        if os.path.exists(localePath):
            self.translator = QTranslator()
            if self.translator.load(localePath):
                QCoreApplication.installTranslator(self.translator)
            else:
                self.translator = None

    def initGui(self):
        #debug("LrsPlugin.initGui")

        self.action = QAction(
            QIcon(os.path.join(os.path.dirname(__file__), "icon.svg")),
            u"LRS", self.iface.mainWindow())

        # Create action that will start plugin configuration
        self.action.setObjectName("lrsAction")
        # connect the action to the run method
        self.action.triggered.connect(self.run)

        # Add toolbar button and menu item
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToVectorMenu(u"&LRS", self.action)

        # Create the docked panel 
        # print "self.iface.mainWindow = %s" % self.iface.mainWindow()
        self.dockWidget = LrsDockWidget(self.iface.mainWindow(), self.iface)
        self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dockWidget)
        self.dockWidget.restoreWidgetGeometry()  # does not work here on plugin reload by reloader

    def unload(self):
        #debug( "LrsPlugin.unload" )
        self.dockWidget.saveWidgetGeometry()
        self.dockWidget.close()
        self.iface.removeDockWidget(self.dockWidget)
        # Remove the plugin menu item and icon
        self.iface.removePluginMenu(u"&LRS", self.action)
        self.iface.removeToolBarIcon(self.action)
        if self.translator:
            QCoreApplication.removeTranslator(self.translator)
            self.translator = None

    # run method that performs all the real work
    def run(self):
        #debug("LrsPlugin.run")
        # show the dialog
        self.dockWidget.restoreWidgetGeometry()
        self.dockWidget.show()
