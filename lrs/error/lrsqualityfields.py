from qgis.PyQt.QtCore import QMetaType
# -*- coding: utf-8 -*-
"""
/***************************************************************************
 LrsPlugin
                                 A QGIS plugin
 Linear reference system builder and editor
                              -------------------
        begin                : 2017-5-29
        copyright            : (C) 2017 by Radim Blažek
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
from qgis.PyQt.QtCore import QVariant
from qgis.core import QgsFields, QgsField


class LrsQualityFields(QgsFields):
    def __init__(self):
        super(LrsQualityFields, self).__init__()

        fields = [
            QgsField('route', QMetaType.Type.QString, "string"),
            QgsField('m_from', QMetaType.Type.Double, "double"),
            QgsField('m_to', QMetaType.Type.Double, "double"),
            QgsField('m_len', QMetaType.Type.Double, "double"),
            QgsField('len', QMetaType.Type.Double, "double"),
            QgsField('err_abs', QMetaType.Type.Double, "double"),
            QgsField('err_rel', QMetaType.Type.Double, "double"),
            QgsField('err_perc', QMetaType.Type.Double, "double"),  # relative in percents
        ]
        for field in fields:
            self.append(field)


LRS_QUALITY_FIELDS = LrsQualityFields()