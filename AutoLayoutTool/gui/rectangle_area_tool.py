# -*- coding: utf-8 -*-
"""
/***************************************************************************
 DsgTools
                                 A QGIS plugin
 Brazilian Army Cartographic Production Tools
                              -------------------
        begin                : 2015-04-07
        git sha              : $Format:%H$
        copyright            : (C) 2014 by Luiz Andrade - Cartographic Engineer @ Brazilian Army
        email                : luiz.claudio@dsg.eb.mil.br
 ***************************************************************************/

/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 3 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

from qgis.core import QgsPointXY
from qgis.gui import QgsMapTool, QgsRubberBand
from qgis.PyQt.QtCore import pyqtSignal
from qgis.PyQt.QtGui import QColor

from ..toolbelt.qgis_compat import POLYGON_GEOMETRY


class RectangleAreaTool(QgsMapTool):
    """
    Map tool to draw a rectangle on the canvas by click and drag.
    rectangleCreated is emitted when the mouse button is released, with the coordinates
    of the start and end points (x1, y1, x2, y2) in the CRS of the canvas.
    """

    rectangleCreated = pyqtSignal(float, float, float, float)

    def __init__(self, canvas, action):
        """
        :param canvas: QgsMapCanvas
        :param action: QAction, checked by QGIS while the tool is active
        """
        QgsMapTool.__init__(self, canvas)

        self.canvas = canvas
        self.active = False
        self.setAction(action)
        self.rubberBand = QgsRubberBand(self.canvas, POLYGON_GEOMETRY)
        # Semi-transparent orange: the map stays visible under the rectangle
        mFillColor = QColor(254, 178, 76, 63)
        self.rubberBand.setColor(mFillColor)
        self.rubberBand.setWidth(1)
        self.reset()

    def reset(self):
        """Forget the current rectangle and clear it from the canvas."""
        self.startPoint = self.endPoint = None
        self.isEmittingPoint = False
        self.rubberBand.reset(POLYGON_GEOMETRY)

    def canvasPressEvent(self, e):
        """
        Mouse button pressed: first corner of the rectangle
        :param e: QgsMapMouseEvent
        """
        self.startPoint = self.toMapCoordinates(e.pos())
        self.endPoint = self.startPoint
        self.isEmittingPoint = True
        self.showRect(self.startPoint, self.endPoint)

    def canvasReleaseEvent(self, e):
        """
        Mouse button released: clear the rectangle and emit its coordinates. A simple click gives
        a zero-size rectangle, refused by the slot (AutoLayoutTool.run_from_rectangle()).
        :param e: QgsMapMouseEvent
        """
        # Release without a press on the canvas: nothing was drawn
        if not self.isEmittingPoint or self.startPoint is None:
            return
        self.isEmittingPoint = False
        self.rubberBand.reset(POLYGON_GEOMETRY)
        # Canvas coordinates are already in the project CRS, which the layout map uses
        self.rectangleCreated.emit(self.startPoint.x(), self.startPoint.y(), self.endPoint.x(), self.endPoint.y())

    def canvasMoveEvent(self, e):
        """
        Mouse moved: update the rectangle while the button is held down
        :param e: QgsMapMouseEvent
        """
        if not self.isEmittingPoint:
            return
        self.endPoint = self.toMapCoordinates(e.pos())
        self.showRect(self.startPoint, self.endPoint)

    def showRect(self, startPoint, endPoint):
        """
        Draw the rectangle on the canvas
        :param startPoint: QgsPointXY, first corner
        :param endPoint: QgsPointXY, opposite corner
        """
        self.rubberBand.reset(POLYGON_GEOMETRY)
        # Flat rectangle: nothing to draw
        if startPoint.x() == endPoint.x() or startPoint.y() == endPoint.y():
            return
        point1 = QgsPointXY(startPoint.x(), startPoint.y())
        point2 = QgsPointXY(startPoint.x(), endPoint.y())
        point3 = QgsPointXY(endPoint.x(), endPoint.y())
        point4 = QgsPointXY(endPoint.x(), startPoint.y())

        self.rubberBand.addPoint(point1, False)
        self.rubberBand.addPoint(point2, False)
        self.rubberBand.addPoint(point3, False)
        self.rubberBand.addPoint(point4, True)  # true to update canvas
        self.rubberBand.show()

    def deactivate(self):
        """Another map tool is selected: hide the rectangle."""
        self.rubberBand.hide()
        QgsMapTool.deactivate(self)
