import string
import math
import dss_thcc_lib.gui_scripts.objects_header_and_column as objects_header_and_column
import pandas as pd
import pathlib
import importlib
import dss_thcc_lib.extra.dss_parser as dss_parser

import importlib.util
pyside6_exists = importlib.util.find_spec("PySide6") is not None
if pyside6_exists:
    from PySide6 import QtCore, QtGui, QtWidgets
else:
    from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_objects(object):
    def setupUi(self, objects):
        objects.setObjectName("objects")
        objects.resize(589, 549)
        objects.setMinimumSize(QtCore.QSize(589, 549))
        objects.setMaximumSize(QtCore.QSize(589, 549))
        self.tabWidget = QtWidgets.QTabWidget(objects)
        self.tabWidget.setGeometry(QtCore.QRect(10, 10, 571, 471))
        self.tabWidget.setObjectName("tabWidget")
        self.tab_linecode = QtWidgets.QWidget()
        self.tab_linecode.setObjectName("tab_linecode")
        self.label_linecodes = QtWidgets.QLabel(self.tab_linecode)
        self.label_linecodes.setGeometry(QtCore.QRect(10, 40, 61, 16))
        self.label_linecodes.setObjectName("label_linecodes")
        self.group_parameters = QtWidgets.QGroupBox(self.tab_linecode)
        self.group_parameters.setGeometry(QtCore.QRect(150, 40, 401, 311))
        self.group_parameters.setObjectName("group_parameters")
        self.edit_r1 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_r1.setGeometry(QtCore.QRect(50, 70, 91, 20))
        self.edit_r1.setObjectName("edit_r1")
        self.label_r1 = QtWidgets.QLabel(self.group_parameters)
        self.label_r1.setGeometry(QtCore.QRect(20, 70, 31, 16))
        self.label_r1.setObjectName("label_r1")
        self.label_r1_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_r1_unit.setGeometry(QtCore.QRect(150, 70, 31, 16))
        self.label_r1_unit.setObjectName("label_r1_unit")
        self.label_r0_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_r0_unit.setGeometry(QtCore.QRect(150, 100, 31, 16))
        self.label_r0_unit.setObjectName("label_r0_unit")
        self.edit_r0 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_r0.setGeometry(QtCore.QRect(50, 100, 91, 20))
        self.edit_r0.setObjectName("edit_r0")
        self.label_r0 = QtWidgets.QLabel(self.group_parameters)
        self.label_r0.setGeometry(QtCore.QRect(20, 100, 31, 16))
        self.label_r0.setObjectName("label_r0")
        self.label_x1_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_x1_unit.setGeometry(QtCore.QRect(150, 130, 31, 16))
        self.label_x1_unit.setObjectName("label_x1_unit")
        self.edit_x1 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_x1.setGeometry(QtCore.QRect(50, 130, 91, 20))
        self.edit_x1.setObjectName("edit_x1")
        self.label_x1 = QtWidgets.QLabel(self.group_parameters)
        self.label_x1.setGeometry(QtCore.QRect(20, 130, 31, 16))
        self.label_x1.setObjectName("label_x1")
        self.label_x0_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_x0_unit.setGeometry(QtCore.QRect(150, 160, 31, 16))
        self.label_x0_unit.setObjectName("label_x0_unit")
        self.edit_x0 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_x0.setGeometry(QtCore.QRect(50, 160, 91, 20))
        self.edit_x0.setObjectName("edit_x0")
        self.label_x0 = QtWidgets.QLabel(self.group_parameters)
        self.label_x0.setGeometry(QtCore.QRect(20, 160, 31, 16))
        self.label_x0.setObjectName("label_x0")
        self.label_c1_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_c1_unit.setGeometry(QtCore.QRect(150, 190, 31, 16))
        self.label_c1_unit.setObjectName("label_c1_unit")
        self.edit_c1 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_c1.setGeometry(QtCore.QRect(50, 190, 91, 20))
        self.edit_c1.setObjectName("edit_c1")
        self.label_c1 = QtWidgets.QLabel(self.group_parameters)
        self.label_c1.setGeometry(QtCore.QRect(20, 190, 31, 16))
        self.label_c1.setObjectName("label_c1")
        self.label_c0_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_c0_unit.setGeometry(QtCore.QRect(150, 220, 31, 16))
        self.label_c0_unit.setObjectName("label_c0_unit")
        self.edit_c0 = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_c0.setGeometry(QtCore.QRect(50, 220, 91, 20))
        self.edit_c0.setObjectName("edit_c0")
        self.label_c0 = QtWidgets.QLabel(self.group_parameters)
        self.label_c0.setGeometry(QtCore.QRect(20, 220, 31, 16))
        self.label_c0.setObjectName("label_c0")
        self.button_linecode_save = QtWidgets.QPushButton(self.group_parameters)
        self.button_linecode_save.setGeometry(QtCore.QRect(150, 270, 75, 23))
        self.button_linecode_save.setObjectName("button_linecode_save")
        self.label_rmatrix = QtWidgets.QLabel(self.group_parameters)
        self.label_rmatrix.setGeometry(QtCore.QRect(210, 70, 41, 16))
        self.label_rmatrix.setObjectName("label_rmatrix")
        self.label_rmatrix_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_rmatrix_unit.setGeometry(QtCore.QRect(360, 70, 31, 16))
        self.label_rmatrix_unit.setObjectName("label_rmatrix_unit")
        self.edit_rmatrix = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_rmatrix.setGeometry(QtCore.QRect(260, 70, 91, 20))
        self.edit_rmatrix.setObjectName("edit_rmatrix")
        self.label_xmatrix = QtWidgets.QLabel(self.group_parameters)
        self.label_xmatrix.setGeometry(QtCore.QRect(210, 100, 41, 16))
        self.label_xmatrix.setObjectName("label_xmatrix")
        self.label_xmatrix_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_xmatrix_unit.setGeometry(QtCore.QRect(360, 100, 31, 16))
        self.label_xmatrix_unit.setObjectName("label_xmatrix_unit")
        self.edit_xmatrix = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_xmatrix.setGeometry(QtCore.QRect(260, 100, 91, 20))
        self.edit_xmatrix.setObjectName("edit_xmatrix")
        self.label_cmatrix = QtWidgets.QLabel(self.group_parameters)
        self.label_cmatrix.setGeometry(QtCore.QRect(210, 130, 41, 16))
        self.label_cmatrix.setObjectName("label_cmatrix")
        self.label_cmatrix_unit = QtWidgets.QLabel(self.group_parameters)
        self.label_cmatrix_unit.setGeometry(QtCore.QRect(360, 130, 31, 16))
        self.label_cmatrix_unit.setObjectName("label_cmatrix_unit")
        self.edit_cmatrix = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_cmatrix.setGeometry(QtCore.QRect(260, 130, 91, 20))
        self.edit_cmatrix.setObjectName("edit_cmatrix")
        self.label_phases = QtWidgets.QLabel(self.group_parameters)
        self.label_phases.setGeometry(QtCore.QRect(210, 160, 41, 16))
        self.label_phases.setObjectName("label_phases")
        self.edit_phases = QtWidgets.QLineEdit(self.group_parameters)
        self.edit_phases.setGeometry(QtCore.QRect(260, 160, 91, 20))
        self.edit_phases.setObjectName("edit_phases")
        self.radio_symmetrical = QtWidgets.QRadioButton(self.group_parameters)
        self.radio_symmetrical.setGeometry(QtCore.QRect(100, 30, 82, 17))
        self.radio_symmetrical.setChecked(True)
        self.radio_symmetrical.setObjectName("radio_symmetrical")
        self.radio_matrix = QtWidgets.QRadioButton(self.group_parameters)
        self.radio_matrix.setGeometry(QtCore.QRect(210, 30, 82, 17))
        self.radio_matrix.setObjectName("radio_matrix")
        self.list_linecodes = QtWidgets.QListWidget(self.tab_linecode)
        self.list_linecodes.setGeometry(QtCore.QRect(10, 60, 121, 271))
        self.list_linecodes.setObjectName("list_linecodes")
        self.button_newlinecode = QtWidgets.QPushButton(self.tab_linecode)
        self.button_newlinecode.setGeometry(QtCore.QRect(10, 340, 121, 23))
        self.button_newlinecode.setObjectName("button_newlinecode")
        self.button_copylinecode = QtWidgets.QPushButton(self.tab_linecode)
        self.button_copylinecode.setGeometry(QtCore.QRect(10, 370, 121, 23))
        self.button_copylinecode.setObjectName("button_copylinecode")
        self.button_linecodesfromdss = QtWidgets.QPushButton(self.tab_linecode)
        self.button_linecodesfromdss.setGeometry(QtCore.QRect(10, 10, 121, 23))
        self.button_linecodesfromdss.setObjectName("button_linecodesfromdss")
        self.tabWidget.addTab(self.tab_linecode, "")
        self.tab_wiredata = QtWidgets.QWidget()
        self.tab_wiredata.setObjectName("tab_wiredata")
        self.tabWidget.addTab(self.tab_wiredata, "")
        self.tab_linespacing = QtWidgets.QWidget()
        self.tab_linespacing.setObjectName("tab_linespacing")
        self.tabWidget.addTab(self.tab_linespacing, "")
        self.tab_linegeometry = QtWidgets.QWidget()
        self.tab_linegeometry.setObjectName("tab_linegeometry")
        self.tabWidget.addTab(self.tab_linegeometry, "")
        self.tab_loadshape = QtWidgets.QWidget()
        self.tab_loadshape.setObjectName("tab_loadshape")


        # Loadshape parameters
        self.group_loadshape_parameters = QtWidgets.QGroupBox(self.tab_loadshape)
        self.group_loadshape_parameters.setLayout(QtWidgets.QGridLayout())
        self.group_loadshape_parameters.setGeometry(QtCore.QRect(150, 40, 401, 401))
        self.group_loadshape_parameters.setObjectName("group_loadshape_parameters")
        parameters_layout = self.group_loadshape_parameters.layout()

        # First row
        self.checkbox_external_file = QtWidgets.QCheckBox()
        self.checkbox_has_headers = QtWidgets.QCheckBox()
        self.checkbox_has_headers.setEnabled(False)
        self.label_external_file_column = QtWidgets.QLabel()
        self.label_external_file_column.setEnabled(False)
        self.combo_column = QtWidgets.QComboBox()
        self.combo_column.setEnabled(False)

        parameters_layout.addWidget(self.checkbox_external_file, 1, 2, 1, 2)
        parameters_layout.addWidget(self.checkbox_has_headers, 1, 4, 1, 2)
        parameters_layout.addWidget(self.label_external_file_column, 1, 7, 1, 2)
        parameters_layout.addWidget(self.combo_column, 1, 8, 1, 2)

        # Second row
        self.label_external_file_path = QtWidgets.QLabel()
        self.edit_external_file_path = QtWidgets.QLineEdit()
        parameters_layout.addWidget(self.label_external_file_path, 2, 1, 1, 1)
        parameters_layout.addWidget(self.edit_external_file_path, 2, 2, 1, 8)

        # Third row
        self.label_npts = QtWidgets.QLabel()
        self.edit_npts = QtWidgets.QLineEdit()
        self.label_npts_unit = QtWidgets.QLabel()
        self.label_interval = QtWidgets.QLabel()
        self.edit_interval = QtWidgets.QLineEdit()
        self.combo_interval = QtWidgets.QComboBox()

        parameters_layout.addWidget(self.label_npts, 3, 1, 1, 1)
        parameters_layout.addWidget(self.edit_npts, 3, 2, 1, 1)
        parameters_layout.addWidget(self.label_npts_unit, 3, 3, 1, 1)
        parameters_layout.addWidget(self.label_interval, 3, 7, 1, 1)
        parameters_layout.addWidget(self.edit_interval, 3, 8, 1, 1)
        parameters_layout.addWidget(self.combo_interval, 3, 9, 1, 1)

        # Third and fourth rows
        points_widget = QtWidgets.QWidget()
        points_layout = QtWidgets.QGridLayout()
        points_widget.setLayout(points_layout)
        points_layout.setContentsMargins(0, 0, 0, 0)

        self.label_mult = QtWidgets.QLabel()
        self.edit_mult = QtWidgets.QLineEdit()
        self.label_mult.setFixedWidth(25)
        self.checkbox_useactual = QtWidgets.QCheckBox()
        self.label_hour = QtWidgets.QLabel()
        self.label_hour.setFixedWidth(25)
        self.edit_hour = QtWidgets.QLineEdit()

        points_layout.addWidget(self.label_mult, 1, 1, 1, 1)
        points_layout.addWidget(self.edit_mult, 1, 2, 1, 7)
        points_layout.addWidget(self.checkbox_useactual, 1, 9, 1, 1)
        points_layout.addWidget(self.label_hour, 2, 1, 1, 1)
        points_layout.addWidget(self.edit_hour, 2, 2, 1, 7)

        parameters_layout.addWidget(points_widget, 4, 1, 2, 9)

        # Plot
        self.loadshape_plot = QtWidgets.QWidget()
        size_policy = QtWidgets.QSizePolicy()
        size_policy.setVerticalPolicy(QtWidgets.QSizePolicy.Policy.Minimum)
        self.loadshape_plot.setSizePolicy(size_policy)
        parameters_layout.addWidget(self.loadshape_plot, 6, 1, 1, 9)

        # Save button
        self.button_loadshape_save = QtWidgets.QPushButton()
        parameters_layout.addWidget(self.button_loadshape_save, 7, 4, 1, 3)

        self.label_loadshapes = QtWidgets.QLabel(self.tab_loadshape)
        self.label_loadshapes.setGeometry(QtCore.QRect(10, 40, 61, 16))
        self.label_loadshapes.setObjectName("label_loadshapes")
        self.button_newloadshape = QtWidgets.QPushButton(self.tab_loadshape)
        self.button_newloadshape.setGeometry(QtCore.QRect(10, 340, 121, 23))
        self.button_newloadshape.setObjectName("button_newloadshape")
        self.button_loadshapesfromdss = QtWidgets.QPushButton(self.tab_loadshape)
        self.button_loadshapesfromdss.setGeometry(QtCore.QRect(10, 10, 121, 23))
        self.button_loadshapesfromdss.setObjectName("button_loadshapesfromdss")
        self.button_copyloadshape = QtWidgets.QPushButton(self.tab_loadshape)
        self.button_copyloadshape.setGeometry(QtCore.QRect(10, 370, 121, 23))
        self.button_copyloadshape.setObjectName("button_copyloadshape")
        self.list_loadshapes = QtWidgets.QListWidget(self.tab_loadshape)
        self.list_loadshapes.setGeometry(QtCore.QRect(10, 60, 121, 271))
        self.list_loadshapes.setObjectName("list_loadshapes")
        self.button_loadshapes_new_csv_folder = QtWidgets.QPushButton(
            self.tab_loadshape
        )
        self.button_loadshapes_new_csv_folder.setGeometry(
            QtCore.QRect(150, 10, 121, 23)
        )
        self.button_loadshapes_new_csv_folder.setLocale(
            QtCore.QLocale(QtCore.QLocale.English, QtCore.QLocale.UnitedStates)
        )
        self.button_loadshapes_new_csv_folder.setObjectName(
            "button_loadshapes_new_csv_folder"
        )
        self.tabWidget.addTab(self.tab_loadshape, "")
        self.button_ok = QtWidgets.QPushButton(objects)
        self.button_ok.setGeometry(QtCore.QRect(190, 520, 75, 23))
        self.button_ok.setObjectName("button_ok")
        self.button_cancel = QtWidgets.QPushButton(objects)
        self.button_cancel.setGeometry(QtCore.QRect(310, 520, 75, 23))
        self.button_cancel.setObjectName("button_cancel")
        self.label_savewarning = QtWidgets.QLabel(objects)
        self.label_savewarning.setGeometry(QtCore.QRect(60, 490, 481, 16))
        self.label_savewarning.setObjectName("label_savewarning")

        # XYCurve widgets
        self.tab_xycurve = QtWidgets.QWidget()
        self.tab_xycurve.setObjectName("tab_xycurve")
        self.group_xycurve_parameters = QtWidgets.QGroupBox(self.tab_xycurve)
        self.group_xycurve_parameters.setGeometry(QtCore.QRect(150, 40, 400, 350))
        self.group_xycurve_parameters.setObjectName("group_xycurve_parameters")
        self.label_xycurves = QtWidgets.QLabel(self.tab_xycurve)
        self.label_xycurves.setGeometry(QtCore.QRect(10, 40, 80, 16))
        self.label_xycurves.setObjectName("label_xycurves")
        self.list_xycurves = QtWidgets.QListWidget(self.tab_xycurve)
        self.list_xycurves.setGeometry(QtCore.QRect(10, 60, 121, 271))
        self.list_xycurves.setObjectName("list_xycurves")
        self.button_newxycurve = QtWidgets.QPushButton(self.tab_xycurve)
        self.button_newxycurve.setGeometry(QtCore.QRect(10, 340, 121, 23))
        self.button_newxycurve.setObjectName("button_newxycurve")
        self.button_copyxycurve = QtWidgets.QPushButton(self.tab_xycurve)
        self.button_copyxycurve.setGeometry(QtCore.QRect(10, 370, 121, 23))
        self.button_copyxycurve.setObjectName("button_copyxycurve")
        self.edit_npts_xycurve = QtWidgets.QLineEdit(self.group_xycurve_parameters)
        self.edit_npts_xycurve.setGeometry(QtCore.QRect(50, 25, 51, 20))
        self.edit_npts_xycurve.setObjectName("edit_npts_xycurve")
        self.label_npts_xycurve = QtWidgets.QLabel(self.group_xycurve_parameters)
        self.label_npts_xycurve.setGeometry(QtCore.QRect(20, 25, 41, 20))
        self.label_npts_xycurve.setObjectName("label_npts_xycurve")
        self.edit_yarray = QtWidgets.QLineEdit(self.group_xycurve_parameters)
        self.edit_yarray.setGeometry(QtCore.QRect(50, 50, 261, 20))
        self.edit_yarray.setObjectName("edit_yarray")
        self.label_yarray = QtWidgets.QLabel(self.group_xycurve_parameters)
        self.label_yarray.setGeometry(QtCore.QRect(10, 50, 41, 20))
        self.label_yarray.setObjectName("label_yarray")
        self.edit_xarray = QtWidgets.QLineEdit(self.group_xycurve_parameters)
        self.edit_xarray.setGeometry(QtCore.QRect(50, 75, 261, 20))
        self.edit_xarray.setObjectName("edit_xarray")
        self.label_xarray = QtWidgets.QLabel(self.group_xycurve_parameters)
        self.label_xarray.setGeometry(QtCore.QRect(10, 75, 41, 20))
        self.label_xarray.setObjectName("label_xarray")
        self.xycurve_plot = QtWidgets.QWidget(self.group_xycurve_parameters)
        self.xycurve_plot.setGeometry(QtCore.QRect(10, 100, 381, 181))
        self.xycurve_plot.setObjectName("xycurve_plot")
        self.button_xycurve_save = QtWidgets.QPushButton(self.group_xycurve_parameters)
        self.button_xycurve_save.setGeometry(QtCore.QRect(163, 300, 75, 23))
        self.button_xycurve_save.setObjectName("button_xycurve_save")

        # TShape widgets
        self.tab_tshape = QtWidgets.QWidget()
        self.tab_tshape.setObjectName("tab_tshape")
        self.group_tshape_parameters = QtWidgets.QGroupBox(self.tab_tshape)
        self.group_tshape_parameters.setGeometry(QtCore.QRect(150, 40, 400, 350))
        self.group_tshape_parameters.setObjectName("group_tshape_parameters")
        self.label_tshapes = QtWidgets.QLabel(self.tab_tshape)
        self.label_tshapes.setGeometry(QtCore.QRect(10, 40, 80, 16))
        self.label_tshapes.setObjectName("label_tshapes")
        self.list_tshapes = QtWidgets.QListWidget(self.tab_tshape)
        self.list_tshapes.setGeometry(QtCore.QRect(10, 60, 121, 271))
        self.list_tshapes.setObjectName("list_tshapes")
        self.button_newtshape = QtWidgets.QPushButton(self.tab_tshape)
        self.button_newtshape.setGeometry(QtCore.QRect(10, 340, 121, 23))
        self.button_newtshape.setObjectName("button_newtshape")
        self.button_copytshape = QtWidgets.QPushButton(self.tab_tshape)
        self.button_copytshape.setGeometry(QtCore.QRect(10, 370, 121, 23))
        self.button_copytshape.setObjectName("button_copytshape")
        self.edit_npts_tshape = QtWidgets.QLineEdit(self.group_tshape_parameters)
        self.edit_npts_tshape.setGeometry(QtCore.QRect(50, 25, 51, 20))
        self.edit_npts_tshape.setObjectName("edit_npts_tshape")
        self.label_npts_tshape = QtWidgets.QLabel(self.group_tshape_parameters)
        self.label_npts_tshape.setGeometry(QtCore.QRect(20, 25, 41, 20))
        self.label_npts_tshape.setObjectName("label_npts_tshape")
        self.edit_temp_tshape = QtWidgets.QLineEdit(self.group_tshape_parameters)
        self.edit_temp_tshape.setGeometry(QtCore.QRect(50, 50, 261, 20))
        self.edit_temp_tshape.setObjectName("edit_temp_tshape")
        self.label_temp_tshape = QtWidgets.QLabel(self.group_tshape_parameters)
        self.label_temp_tshape.setGeometry(QtCore.QRect(10, 50, 41, 20))
        self.label_temp_tshape.setObjectName("label_temp_tshape")
        self.edit_interval_tshape = QtWidgets.QLineEdit(self.group_tshape_parameters)
        self.edit_interval_tshape.setGeometry(QtCore.QRect(50, 75, 51, 20))
        self.edit_interval_tshape.setObjectName("edit_interval_tshape")
        self.label_interval_tshape = QtWidgets.QLabel(self.group_tshape_parameters)
        self.label_interval_tshape.setGeometry(QtCore.QRect(10, 75, 41, 20))
        self.label_interval_tshape.setObjectName("label_interval_tshape")
        self.combo_interval_tshape = QtWidgets.QComboBox(self.group_tshape_parameters)
        self.combo_interval_tshape.setGeometry(QtCore.QRect(105, 75, 41, 20))
        self.combo_interval_tshape.setObjectName("combo_interval")
        self.combo_interval_tshape.addItem("")
        self.tshape_plot = QtWidgets.QWidget(self.group_tshape_parameters)
        self.tshape_plot.setGeometry(QtCore.QRect(10, 100, 381, 181))
        self.tshape_plot.setObjectName("tshape_plot")
        self.button_tshape_save = QtWidgets.QPushButton(self.group_tshape_parameters)
        self.button_tshape_save.setGeometry(QtCore.QRect(163, 300, 75, 23))
        self.button_tshape_save.setObjectName("button_tshape_save")

        self.retranslateUi(objects)
        self.tabWidget.setCurrentIndex(4)
        QtCore.QMetaObject.connectSlotsByName(objects)

        # Add objects to the layout

    def retranslateUi(self, objects):
        _translate = QtCore.QCoreApplication.translate
        objects.setWindowTitle(_translate("objects", "General objects"))
        self.label_linecodes.setText(_translate("objects", "LineCodes"))
        self.group_parameters.setTitle(_translate("objects", "Parameters"))
        self.label_r1.setText(_translate("objects", "R1"))
        self.label_r1_unit.setText(_translate("objects", "Ω/km"))
        self.label_r0_unit.setText(_translate("objects", "Ω/km"))
        self.label_r0.setText(_translate("objects", "R0"))
        self.label_x1_unit.setText(_translate("objects", "Ω/km"))
        self.label_x1.setText(_translate("objects", "X1"))
        self.label_x0_unit.setText(_translate("objects", "Ω/km"))
        self.label_x0.setText(_translate("objects", "X0"))
        self.label_c1_unit.setText(_translate("objects", "nF/km"))
        self.label_c1.setText(_translate("objects", "C1"))
        self.label_c0_unit.setText(_translate("objects", "nF/km"))
        self.label_c0.setText(_translate("objects", "C0"))
        self.button_linecode_save.setText(_translate("objects", "Save"))
        self.label_rmatrix.setText(_translate("objects", "rmatrix"))
        self.label_rmatrix_unit.setText(_translate("objects", "Ω/km"))
        self.label_xmatrix.setText(_translate("objects", "xmatrix"))
        self.label_xmatrix_unit.setText(_translate("objects", "Ω/km"))
        self.label_cmatrix.setText(_translate("objects", "cmatrix"))
        self.label_cmatrix_unit.setText(_translate("objects", "nF/km"))
        self.label_phases.setText(_translate("objects", "nphases"))
        self.radio_symmetrical.setText(_translate("objects", "Symmetrical"))
        self.radio_matrix.setText(_translate("objects", "Matrix"))
        self.button_newlinecode.setText(_translate("objects", "New"))
        self.button_copylinecode.setText(_translate("objects", "Copy selected"))
        self.button_linecodesfromdss.setText(
            _translate("objects", "Add from .dss file")
        )
        self.tabWidget.setTabText(
            self.tabWidget.indexOf(self.tab_linecode), _translate("objects", "LineCode")
        )
        self.tabWidget.setTabText(
            self.tabWidget.indexOf(self.tab_wiredata), _translate("objects", "WireData")
        )
        self.tabWidget.setTabText(
            self.tabWidget.indexOf(self.tab_linespacing),
            _translate("objects", "LineSpacing"),
        )
        self.tabWidget.setTabText(
            self.tabWidget.indexOf(self.tab_linegeometry),
            _translate("objects", "LineGeometry"),
        )
        self.group_loadshape_parameters.setTitle(_translate("objects", "Parameters"))
        self.button_loadshape_save.setText(_translate("objects", "Save"))
        self.label_npts.setText(_translate("objects", "npts"))
        self.label_npts_unit.setText(_translate("objects", "points"))
        self.label_interval.setText(_translate("objects", "interval"))
        self.label_mult.setText(_translate("objects", "mult"))
        self.label_hour.setText(_translate("objects", "hour"))
        self.combo_interval.addItem(_translate("objects", "h"))
        self.combo_interval.addItem(_translate("objects", "min"))
        self.combo_interval.addItem(_translate("objects", "s"))
        self.checkbox_useactual.setToolTip(
            _translate("objects", "Values are not multipliers, but absolute.")
        )
        self.checkbox_useactual.setText(_translate("objects", "UseActual"))
        self.checkbox_external_file.setToolTip(
            _translate("objects", "Data points are defined by a CSV file.")
        )
        self.checkbox_external_file.setText(_translate("objects", "External File"))
        self.combo_column.setItemText(1, _translate("objects", "1"))
        self.combo_column.setCurrentText("1")
        self.label_external_file_path.setText(_translate("objects", "Path"))
        self.label_external_file_column.setText(_translate("objects", "Column"))
        self.checkbox_has_headers.setToolTip(
            _translate("objects", "The first line of the CSV is not a data point.")
        )
        self.checkbox_has_headers.setText(_translate("objects", "Headers"))
        self.label_loadshapes.setText(_translate("objects", "LoadShapes"))
        self.button_newloadshape.setText(_translate("objects", "New"))
        self.button_loadshapesfromdss.setText(_translate("objects", "Add from file"))
        self.button_copyloadshape.setText(_translate("objects", "Copy selected"))
        self.button_loadshapes_new_csv_folder.setToolTip(
            _translate(
                "objects",
                "Many CSV files are missing. If they were moved, or the model was shared, choose another base folder.",
            )
        )
        self.button_loadshapes_new_csv_folder.setText(
            _translate("objects", "Fix CSVs base folder")
        )
        self.tabWidget.setTabText(
            self.tabWidget.indexOf(self.tab_loadshape),
            _translate("objects", "LoadShape"),
        )
        self.button_ok.setText(_translate("objects", "Save"))
        self.button_cancel.setText(_translate("objects", "Cancel"))
        self.label_savewarning.setText(
            _translate(
                "objects",
                "Warning: changes are independent from the schematic model "
                "and cannot be restored once saved.",
            )
        )

        # XYCurve Widgets
        self.button_newxycurve.setText(_translate("objects", "New"))
        self.button_copyxycurve.setText(_translate("objects", "Copy selected"))
        self.group_xycurve_parameters.setTitle(_translate("objects", "Parameters"))
        self.label_yarray.setText(_translate("objects", "Yarray"))
        self.label_xarray.setText(_translate("objects", "Xarray"))
        self.button_xycurve_save.setText(_translate("objects", "Save"))
        self.label_xycurves.setText(_translate("objects", "XYCurve Names"))
        self.label_npts_xycurve.setText(_translate("objects", "npts"))
        # TShape Widgets
        self.button_newtshape.setText(_translate("objects", "New"))
        self.button_copytshape.setText(_translate("objects", "Copy selected"))
        self.group_tshape_parameters.setTitle(_translate("objects", "Parameters"))
        self.label_temp_tshape.setText(_translate("objects", "Temp"))
        self.label_interval_tshape.setText(_translate("objects", "Interval"))
        self.combo_interval_tshape.setItemText(0, _translate("objects", "h"))
        self.button_tshape_save.setText(_translate("objects", "Save"))
        self.label_tshapes.setText(_translate("objects", "TShape Names"))
        self.label_npts_tshape.setText(_translate("objects", "npts"))

    def edited(self):
        self.linecode_pars = {
            "symmetrical": {
                "r1": self.edit_r1,
                "r0": self.edit_r0,
                "x1": self.edit_x1,
                "x0": self.edit_x0,
                "c1": self.edit_c1,
                "c0": self.edit_c0,
            },
            "matrix": {
                "nphases": self.edit_phases,
                "rmatrix": self.edit_rmatrix,
                "xmatrix": self.edit_xmatrix,
                "cmatrix": self.edit_cmatrix,
            },
        }

        self.loadshape_pars = {
            "npts": self.edit_npts,
            "interval": self.edit_interval,
            "mult": self.edit_mult,
            "hour": self.edit_hour,
            "interval_unit": self.combo_interval,
            "useactual": self.checkbox_useactual,
            "csv_file": self.checkbox_external_file,
            "csv_path": self.edit_external_file_path,
            "headers": self.checkbox_has_headers,
            "column": self.combo_column,
        }

        self.xycurve_pars = {
            "npts": self.edit_npts_xycurve,
            "xarray": self.edit_xarray,
            "yarray": self.edit_yarray,
        }

        self.tshape_pars = {
            "npts": self.edit_npts_tshape,
            "temp": self.edit_temp_tshape,
            "interval": self.edit_interval_tshape,
        }

        self.double_validator = QtGui.QDoubleValidator()
        self.int_validator = QtGui.QIntValidator()
        self.npts_validator = QtGui.QIntValidator(bottom=0, top=0)
        self.edit_r0.setValidator(self.double_validator)
        self.edit_c0.setValidator(self.double_validator)
        self.edit_c1.setValidator(self.double_validator)
        self.edit_r1.setValidator(self.double_validator)
        self.edit_x0.setValidator(self.double_validator)
        self.edit_x1.setValidator(self.double_validator)
        self.edit_phases.setValidator(self.int_validator)
        self.edit_npts.setValidator(self.npts_validator)
        self.edit_interval.setValidator(self.double_validator)

        self.button_linecode_save.setDisabled(True)
        self.button_loadshape_save.setDisabled(True)

        self.edit_external_file_path.setReadOnly(True)
        self.edit_mult.setMaxLength(2000000)

        # Hide all tabs
        self.tabWidget.clear()

        self.button_loadshapes_new_csv_folder.setVisible(False)

    def create_loadshape_plot(self):
        from matplotlib import rc
        import matplotlib.figure
        from matplotlib.backends.backend_qt5agg import FigureCanvas

        # Font
        rc("font", **{"size": 8})

        self.loadshape_plot_grid = QtWidgets.QGridLayout()
        self.loadshape_plot.setLayout(self.loadshape_plot_grid)

        # Add widgets from the matplotlib backend
        self.figure_loadshape = matplotlib.figure.Figure()
        self.canvas_loadshape = FigureCanvas(self.figure_loadshape)
        self.loadshape_plot_grid.addWidget(self.canvas_loadshape)

        # self.addToolBar(QtCore.Qt.BottomToolBarArea, self.toolbar)

        self.loadshape_subplot = self.figure_loadshape.add_subplot(
            111, position=[0.12, 0.2, 0.76, 0.7]
        )
        self.loadshape_subplot.set_xlim([0, 4])
        self.loadshape_subplot.set_ylim([0, 4])
        self.loadshape_subplot.grid(which="both")

    def create_xycurve_plot(self):
        from matplotlib import rc
        import matplotlib.figure
        from matplotlib.backends.backend_qt5agg import FigureCanvas

        # Font
        rc("font", **{"size": 8})  # XYCurve
        self.xycurve_plot_grid = QtWidgets.QGridLayout()
        self.xycurve_plot.setLayout(self.xycurve_plot_grid)
        self.figure_xycurve = matplotlib.figure.Figure()
        self.canvas_xycurve = FigureCanvas(self.figure_xycurve)
        self.xycurve_plot_grid.addWidget(self.canvas_xycurve)
        self.xycurve_subplot = self.figure_xycurve.add_subplot(
            111, position=[0.12, 0.2, 0.76, 0.7]
        )
        self.xycurve_subplot.set_xlim([0, 4])
        self.xycurve_subplot.set_ylim([0, 4])
        self.xycurve_subplot.grid(which="both")

    def create_tshape_plot(self):
        from matplotlib import rc
        import matplotlib.figure
        from matplotlib.backends.backend_qt5agg import FigureCanvas

        # Font
        rc("font", **{"size": 8})  # XYCurve
        self.tshape_plot_grid = QtWidgets.QGridLayout()
        self.tshape_plot.setLayout(self.tshape_plot_grid)
        self.figure_tshape = matplotlib.figure.Figure()
        self.canvas_tshape = FigureCanvas(self.figure_tshape)
        self.tshape_plot_grid.addWidget(self.canvas_tshape)
        self.tshape_subplot = self.figure_tshape.add_subplot(
            111, position=[0.12, 0.2, 0.76, 0.7]
        )
        self.tshape_subplot.set_xlim([0, 4])
        self.tshape_subplot.set_ylim([0, 4])
        self.tshape_subplot.grid(which="both")

    def return_list_of_floats(self, str_input):
        try:
            import ast

            evaluated_input = ast.literal_eval(str_input)
            return_list = []
            if type(evaluated_input) == list:
                for elem in evaluated_input:
                    f_val = float(elem)
                    return_list.append(f_val)
                return return_list
        except ValueError:
            return None
        except SyntaxError:
            # May be using spaces instead of commas to separate values
            return None


class GeneralObjects(QtWidgets.QDialog, Ui_objects):
    def __init__(self, obj_type, obj_dicts={}, mdl=None):
        super().__init__()
        self.setupUi(self)
        self.edited()

        self.obj_dicts = obj_dicts
        self.mdl = mdl
        self.obj_type = obj_type.lower()

        self.linecodes_dict = {}
        self.loadshape_dict = {}
        self.linespacing_dict = {}
        self.wiredata_dict = {}
        self.linegeometry_dict = {}
        self.xycurve_dict = {}
        self.tshape_dict = {}

        if self.obj_type == "linecode":
            self.tabWidget.addTab(self.tab_linecode, "LineCode")
        elif self.obj_type == "wiredata":
            self.tabWidget.addTab(self.tab_wiredata, "WireData")
        elif self.obj_type == "linespacing":
            self.tabWidget.addTab(self.tab_linespacing, "LineSpacing")
        elif self.obj_type == "linegeometry":
            self.tabWidget.addTab(self.tab_linegeometry, "LineGeometry")
        elif self.obj_type == "loadshape":
            self.tabWidget.addTab(self.tab_loadshape, "LoadShape")
        elif self.obj_type == "xycurve":
            self.tabWidget.addTab(self.tab_xycurve, "XYCurve")
        elif self.obj_type == "tshape":
            self.tabWidget.addTab(self.tab_tshape, "TShape")

        # Auxiliary vars
        self.old_listitem_name = ""
        self.valid_characters = list(
            string.ascii_lowercase + string.ascii_uppercase + string.digits + "_<>:-"
        )
        self.list_loadshapes_not_found = []

        ## Signals

        # Lists
        self.old_listitem_name = ""
        self.new_listitem_name = ""
        self.changing_listitem = None
        self.list_linecodes.itemDoubleClicked.connect(self.rename_object_step1)
        self.linecodes_delegate = self.list_linecodes.itemDelegate()
        self.linecodes_delegate.commitData.connect(
            lambda txt: self.rename_object_step2(txt.text())
        )
        self.linecodes_delegate.closeEditor.connect(
            lambda _: self.rename_object_step3("linecode")
        )
        self.list_linecodes.itemSelectionChanged.connect(
            lambda: self.update_parameters_from_dict(self.list_linecodes)
        )

        self.list_loadshapes.itemDoubleClicked.connect(self.rename_object_step1)
        self.loadshapes_delegate = self.list_loadshapes.itemDelegate()
        self.loadshapes_delegate.commitData.connect(
            lambda txt: self.rename_object_step2(txt.text())
        )
        self.loadshapes_delegate.closeEditor.connect(
            lambda _: self.rename_object_step3("loadshape")
        )
        self.list_loadshapes.itemSelectionChanged.connect(
            lambda: self.update_parameters_from_dict(self.list_loadshapes)
        )
        self.list_loadshapes.itemSelectionChanged.connect(self.update_csv_parameters)

        self.list_xycurves.itemDoubleClicked.connect(self.rename_object_step1)
        self.xycurves_delegate = self.list_xycurves.itemDelegate()
        self.xycurves_delegate.commitData.connect(
            lambda txt: self.rename_object_step2(txt.text())
        )
        self.xycurves_delegate.closeEditor.connect(
            lambda _: self.rename_object_step3("xycurve")
        )
        self.list_xycurves.itemSelectionChanged.connect(
            lambda: self.update_parameters_from_dict(self.list_xycurves)
        )

        self.list_tshapes.itemDoubleClicked.connect(self.rename_object_step1)
        self.tshapes_delegate = self.list_tshapes.itemDelegate()
        self.tshapes_delegate.commitData.connect(
            lambda txt: self.rename_object_step2(txt.text())
        )
        self.tshapes_delegate.closeEditor.connect(
            lambda _: self.rename_object_step3("tshape")
        )
        self.list_tshapes.itemSelectionChanged.connect(
            lambda: self.update_parameters_from_dict(self.list_tshapes)
        )

        # Keyboard shortcuts
        if self.obj_type == "linecode":
            del_list_widget = self.list_linecodes
        elif self.obj_type == "loadshape":
            del_list_widget = self.list_loadshapes
        elif self.obj_type == "xycurve":
            del_list_widget = self.list_xycurves
        elif self.obj_type == "tshape":
            del_list_widget = self.list_tshapes

        shortcut_module = QtGui if pyside6_exists else QtWidgets
        self.delete_shortcut = shortcut_module.QShortcut("Delete", del_list_widget)
        self.delete_shortcut.activated.connect(
            lambda: self.delete_object(del_list_widget)
        )

        # Buttons
        self.button_newlinecode.clicked.connect(lambda: self.new_object("linecode"))
        self.button_copylinecode.clicked.connect(lambda: self.copy_object("linecode"))
        self.button_linecode_save.clicked.connect(
            lambda: self.save_parameters("linecode")
        )
        self.button_linecodesfromdss.clicked.connect(
            lambda: self.add_from_file("linecode")
        )

        self.button_newloadshape.clicked.connect(lambda: self.new_object("loadshape"))
        self.button_copyloadshape.clicked.connect(lambda: self.copy_object("loadshape"))
        self.button_loadshape_save.clicked.connect(
            lambda: self.save_parameters("loadshape")
        )
        self.button_loadshapesfromdss.clicked.connect(
            lambda: self.add_from_file("loadshape")
        )

        self.button_newxycurve.clicked.connect(lambda: self.new_object("xycurve"))
        self.button_copyxycurve.clicked.connect(lambda: self.copy_object("xycurve"))
        self.button_xycurve_save.clicked.connect(
            lambda: self.save_parameters("xycurve")
        )

        self.button_newtshape.clicked.connect(lambda: self.new_object("tshape"))
        self.button_copytshape.clicked.connect(lambda: self.copy_object("tshape"))
        self.button_tshape_save.clicked.connect(lambda: self.save_parameters("tshape"))

        self.button_ok.clicked.connect(self.return_updated_dict)
        self.button_cancel.clicked.connect(self.reject)

        self.button_loadshapes_new_csv_folder.clicked.connect(self.fix_csv_base_folder)

        # Radio buttons
        self.radio_symmetrical.toggled.connect(
            lambda: self.radio_button_status("linecode")
        )
        self.radio_matrix.toggled.connect(lambda: self.radio_button_status("linecode"))
        self.radio_matrix.toggled.connect(
            lambda txt: self.parameter_pending_save(txt, self.list_linecodes)
        )

        # Highlight parameters changed but not saved
        # LineCode
        for param, widget in self.linecode_pars.get("symmetrical").items():
            widget.textEdited.connect(
                lambda txt: self.parameter_pending_save(txt, self.list_linecodes)
            )
        for param, widget in self.linecode_pars.get("matrix").items():
            widget.textEdited.connect(
                lambda txt: self.parameter_pending_save(txt, self.list_linecodes)
            )
        # LoadShape
        self.edit_npts.textEdited.connect(self.npts_validation)
        for param, widget in self.loadshape_pars.items():
            if isinstance(widget, QtWidgets.QComboBox):
                widget.currentIndexChanged.connect(
                    lambda txt: self.parameter_pending_save(txt, self.list_loadshapes)
                )
                if widget == self.combo_column:
                    widget.currentIndexChanged.connect(self.update_csv_parameters)
            elif isinstance(widget, QtWidgets.QCheckBox):
                widget.clicked.connect(
                    lambda txt: self.parameter_pending_save(txt, self.list_loadshapes)
                )
                if widget == self.checkbox_external_file:
                    widget.clicked.connect(
                        (
                            lambda _: self.keep_ext_state(
                                self.checkbox_external_file.isChecked()
                            )
                        )
                    )
                if widget == self.checkbox_has_headers:
                    widget.clicked.connect(self.update_csv_parameters)
            else:
                widget.textEdited.connect(
                    lambda txt: self.parameter_pending_save(txt, self.list_loadshapes)
                )
                widget.textEdited.connect(
                    lambda txt: self.update_plot(self.loadshape_subplot)
                )
        # XYCurve
        self.edit_npts_xycurve.textEdited.connect(self.npts_validation)
        for param, widget in self.xycurve_pars.items():
            widget.textEdited.connect(
                lambda txt: self.parameter_pending_save(txt, self.list_xycurves)
            )
            widget.textEdited.connect(
                lambda txt: self.update_plot(self.xycurve_subplot)
            )
        # TShape
        self.edit_npts_tshape.textEdited.connect(self.npts_validation)
        for param, widget in self.tshape_pars.items():
            widget.textEdited.connect(
                lambda txt: self.parameter_pending_save(txt, self.list_tshapes)
            )
            widget.textEdited.connect(lambda txt: self.update_plot(self.tshape_subplot))

        # Phases limit
        self.edit_phases.textChanged.connect(self.cap_phases)

        # Initialize dictionaries
        self.get_object_dicts()

        # Initialize parameters
        self.radio_button_status("linecode")

        # Initialize list widgets
        self.update_lists_with_names(start=True)
        self.test_csv_files()

        # Plots
        if self.obj_type == "loadshape":
            self.create_loadshape_plot()
            self.update_plot(self.loadshape_subplot)
        elif self.obj_type == "xycurve":
            self.create_xycurve_plot()
            self.update_plot(self.xycurve_subplot)
        elif self.obj_type == "tshape":
            self.create_tshape_plot()
            self.update_plot(self.tshape_subplot)

    def npts_validation(self):
        mult_points = self.return_list_of_floats(self.edit_mult.text())
        max = len(mult_points) if mult_points else 0

        self.npts_validator.setTop(max)
        result, _, _ = self.npts_validator.validate(self.edit_npts.text(), 0)

        if not self.edit_npts.text() == "":
            if not result == 2:
                self.edit_npts.setText(f"{max}")

    def keep_ext_state(self, new):
        self.checkbox_external_file.setChecked(not new)

    def get_obj_defaults(self, obj_type):
        if obj_type == "linecode":
            linecode_def = {
                "mode": "symmetrical",
                "r1": "0.1903",
                "r0": "0.5853",
                "x1": "0.3957",
                "x0": "1.3278",
                "c1": "11.155",
                "c0": "5.2493",
            }

            return linecode_def

        elif obj_type == "loadshape":
            loadshape_def = {
                "npts": "23",
                "mult": "[0.4, 0.3, 0.2, 0.2, 0.2, 0.2, 0.3, 0.5, 0.6, 0.7, 0.7, 0.8, 0.7, 0.7, 0.8, 0.8, 0.8, 1.0, 1.0, 1.0, 1.0, 0.9, 0.7, 0.5]",
                "interval": "1",
                "interval_unit": "h",
                "hour": "",
                "useactual": "False",
                "csv_file": "False",
                "csv_path": "",
                "headers": "False",
                "column": "1",
            }

            return loadshape_def

        elif obj_type == "xycurve":
            xycurve_def = {
                "npts": "5",
                "yarray": "[0.2, 0.4, 0.6, 0.8, 1.0]",
                "xarray": "[1.0, 2.0, 3.0, 4.0, 5.0]",
            }

            return xycurve_def

        elif obj_type == "tshape":
            tshape_def = {
                "npts": "24",
                "temp": "[25, 25, 25, 25, 25, 25, 25, 25, 35, 40, 45, 50, 60, 60, 55, 40, 35, 30, 25, 25, 25, 25, 25, 25]",
                "interval": "1",
            }
            return tshape_def

    def update_plot(self, plot_object):
        if self.obj_type == "loadshape":
            canvas_obj = self.canvas_loadshape
            mult_values = self.return_list_of_floats(self.edit_mult.text())
            hour_values = self.return_list_of_floats(self.edit_hour.text())
            interval = self.edit_interval.text()
            npts = self.edit_npts.text()
        elif self.obj_type == "xycurve":
            canvas_obj = self.canvas_xycurve
            mult_values = self.return_list_of_floats(self.edit_yarray.text())
            hour_values = self.return_list_of_floats(self.edit_xarray.text())
            interval = "0"
            npts = self.edit_npts_xycurve.text()
        elif self.obj_type == "tshape":
            canvas_obj = self.canvas_tshape
            mult_values = self.return_list_of_floats(self.edit_temp_tshape.text())
            plot_points = len(mult_values)
            hour_values = [h for h in range(plot_points)]
            interval = "1"
            npts = self.edit_npts_tshape.text()

        if npts and not npts == "-" and interval and not interval == "-":
            npts = int(npts)
            interval = float(interval)

            if mult_values and npts > 1 and interval >= 0:
                if interval == 0:
                    if hour_values:
                        xdata = hour_values[:npts]
                        ydata = mult_values[: len(xdata)]
                        ydata.extend([0] * (len(xdata) - len(ydata)))  # Zero padding
                    else:
                        xdata = None
                else:
                    xdata = [0] + [n * interval for n in list(range(1, npts))]
                    ydata = mult_values[: len(xdata)]
                    ydata.extend([0] * (len(xdata) - len(ydata)))  # Zero padding

                plot_object.cla()
                if xdata and ydata:
                    plot_object.set_xlim([min(xdata), max(xdata)])
                    min_y = math.floor(min(ydata))
                    max_y = math.ceil(max(ydata))
                    y_tick_num = (max_y - min_y) / 4
                    plot_object.set_ylim(
                        [min_y - (y_tick_num * 0.2), max_y + (y_tick_num * 0.2)]
                    )
                    plot_object.set_yticks([min_y + y_tick_num * n for n in range(5)])
                    min_x = min(xdata)
                    max_x = max(xdata)
                    x_tick_num = (max_x - min_x) / 4
                    plot_object.set_xticks([min_x + x_tick_num * n for n in range(5)])
                    plot_object.plot(xdata, ydata, "r")
                    plot_object.grid(which="both")
                canvas_obj.draw()

            else:
                plot_object.cla()
                plot_object.set_xlim([0, 4])
                plot_object.set_ylim([0, 4])
                plot_object.grid(which="both")
                canvas_obj.draw()
        else:
            plot_object.cla()
            plot_object.set_xlim([0, 4])
            plot_object.set_ylim([0, 4])
            plot_object.grid(which="both")
            canvas_obj.draw()

    def get_object_dicts(self):
        linecode_def = {"Default": self.get_obj_defaults("linecode")}
        loadshape_def = {"Default": self.get_obj_defaults("loadshape")}
        xycurve_def = {"Default": self.get_obj_defaults("xycurve")}
        tshape_def = {"Default": self.get_obj_defaults("tshape")}

        if self.obj_dicts:
            if self.obj_dicts.get("linecodes"):
                self.linecodes_dict.update(self.obj_dicts.get("linecodes"))
            else:
                self.linecodes_dict.update(linecode_def)

            if self.obj_dicts.get("loadshapes"):
                self.loadshape_dict.update(self.obj_dicts.get("loadshapes"))
            else:
                self.loadshape_dict.update(loadshape_def)

            if self.obj_dicts.get("xycurves"):
                self.xycurve_dict.update(self.obj_dicts.get("xycurves"))
            else:
                self.xycurve_dict.update(xycurve_def)

            if self.obj_dicts.get("tshapes"):
                self.tshape_dict.update(self.obj_dicts.get("tshapes"))
            else:
                self.tshape_dict.update(tshape_def)
        else:
            self.linecodes_dict.update(linecode_def)
            self.loadshape_dict.update(loadshape_def)
            self.xycurve_dict.update(xycurve_def)
            self.tshape_dict.update(tshape_def)

    def update_lists_with_names(self, start=False):
        # LineCodes
        self.list_linecodes.clear()
        linecode_names = list(self.linecodes_dict.keys())

        if linecode_names:
            linecode_names.sort()

            self.list_linecodes.addItems(linecode_names)
            for idx in range(self.list_linecodes.count()):
                item = self.list_linecodes.item(idx)
                item.setFlags(item.flags() | QtCore.Qt.ItemIsEditable)
        if start:
            self.list_linecodes.setCurrentRow(0)

        # LoadShapes
        self.list_loadshapes.clear()
        loadshape_names = list(self.loadshape_dict.keys())

        if loadshape_names:
            loadshape_names.sort()

            self.list_loadshapes.addItems(loadshape_names)
            for idx in range(self.list_loadshapes.count()):
                item = self.list_loadshapes.item(idx)
                item.setFlags(item.flags() | QtCore.Qt.ItemIsEditable)
        if start:
            self.list_loadshapes.setCurrentRow(0)

        # XYCurves
        self.list_xycurves.clear()
        xycurve_names = list(self.xycurve_dict.keys())
        if xycurve_names:
            xycurve_names.sort()
            self.list_xycurves.addItems(xycurve_names)
            for idx in range(self.list_xycurves.count()):
                item = self.list_xycurves.item(idx)
                item.setFlags(item.flags() | QtCore.Qt.ItemIsEditable)
        if start:
            self.list_xycurves.setCurrentRow(0)

        # TShapes
        self.list_tshapes.clear()
        tshape_names = list(self.tshape_dict.keys())
        if tshape_names:
            tshape_names.sort()
            self.list_tshapes.addItems(tshape_names)
            for idx in range(self.list_tshapes.count()):
                item = self.list_tshapes.item(idx)
                item.setFlags(item.flags() | QtCore.Qt.ItemIsEditable)
        if start:
            self.list_tshapes.setCurrentRow(0)

    def update_parameters_from_dict(self, obj_list):
        # Linecode
        if obj_list == self.list_linecodes:
            self.radio_button_status("linecode")

            if obj_list.currentItem():
                linecode_name = obj_list.currentItem().text()

                if self.linecodes_dict.get(linecode_name).get("mode") == "symmetrical":
                    self.radio_symmetrical.setChecked(True)
                elif self.linecodes_dict.get(linecode_name).get("mode") == "matrix":
                    self.radio_matrix.setChecked(True)

                mode = "symmetrical" if self.radio_symmetrical.isChecked() else "matrix"

                # Process linecode parameters
                for par in self.linecode_pars.get(mode):
                    par_value = self.linecodes_dict.get(linecode_name).get(par)
                    if par_value:
                        if isinstance(
                            self.linecode_pars.get(mode).get(par), QtWidgets.QLineEdit
                        ):
                            self.linecode_pars.get(mode).get(par).setText(
                                f"{par_value}"
                            )
                            self.linecode_pars.get(mode).get(par).setStyleSheet(
                                "color: black;"
                            )
                    else:
                        if isinstance(
                            self.linecode_pars.get(mode).get(par), QtWidgets.QLineEdit
                        ):
                            self.linecode_pars.get(mode).get(par).setText(f"")
                            self.linecode_pars.get(mode).get(par).setStyleSheet(
                                "color: black;"
                            )
            else:
                # Blank out the parameters
                mode = "symmetrical" if self.radio_symmetrical.isChecked() else "matrix"
                for par in self.linecode_pars.get(mode):
                    self.linecode_pars.get(mode).get(par).setText(f"")

        # LoadShape
        elif obj_list == self.list_loadshapes:
            if obj_list.currentItem():
                loadshape_name = obj_list.currentItem().text()

                use_external_file = (
                    self.loadshape_dict.get(loadshape_name).get("csv_file") == "True"
                )
                if use_external_file:
                    headers = self.loadshape_dict.get(loadshape_name).get("headers")
                    column = self.loadshape_dict.get(loadshape_name).get("column")
                    external_file_path = self.loadshape_dict.get(loadshape_name).get(
                        "csv_path"
                    )
                    datapoints, columns = self.get_points_from_csv(
                        external_file_path, headers, column
                    )

                    current_selected_combo = self.combo_column.currentText()
                    self.combo_column.clear()
                    self.combo_column.addItems(columns)
                    if current_selected_combo in columns:
                        self.combo_column.setCurrentText(
                            current_selected_combo
                        ) if headers == "True" else None
                    else:
                        self.combo_column.setCurrentText(
                            "1"
                        ) if headers == "True" else None
                else:
                    self.combo_column.clear()

                self.checkbox_has_headers.setEnabled(use_external_file)
                self.label_external_file_column.setEnabled(use_external_file)
                self.combo_column.setEnabled(use_external_file)
                self.checkbox_external_file.setChecked(use_external_file)
                self.edit_external_file_path.setText("")
                self.edit_external_file_path.setEnabled(use_external_file)
                self.edit_mult.setReadOnly(use_external_file)

                # Process loadshape parameters
                for par in self.loadshape_pars:
                    if par == "mult" and use_external_file:
                        par_value = datapoints
                    else:
                        par_value = self.loadshape_dict.get(loadshape_name).get(par)
                    if par_value:
                        if isinstance(
                            self.loadshape_pars.get(par), QtWidgets.QLineEdit
                        ):
                            self.loadshape_pars.get(par).setText(f"{par_value}")
                            self.loadshape_pars.get(par).setStyleSheet("color: black;")
                        elif self.loadshape_pars.get(par) == self.combo_interval:
                            idx_dict = {"h": 0, "min": 1, "s": 2}
                            self.loadshape_pars.get(par).setCurrentIndex(
                                idx_dict.get(par_value)
                            )
                            self.loadshape_pars.get(par).setStyleSheet("color: black;")
                        elif isinstance(
                            self.loadshape_pars.get(par), QtWidgets.QComboBox
                        ):
                            self.loadshape_pars.get(par).setCurrentText(par_value)
                            self.loadshape_pars.get(par).setStyleSheet("color: black;")
                        elif isinstance(
                            self.loadshape_pars.get(par), QtWidgets.QCheckBox
                        ):
                            self.loadshape_pars.get(par).setChecked(par_value == "True")
                            self.loadshape_pars.get(par).setStyleSheet("color: black;")

            else:
                for par in self.loadshape_pars:
                    if not par == "interval_unit":
                        self.loadshape_pars.get(par).setText(f"")

            if hasattr(self, "loadshape_subplot"):
                self.update_plot(self.loadshape_subplot)

        elif obj_list == self.list_xycurves:
            if obj_list.currentItem():
                xycurve_name = obj_list.currentItem().text()

                use_external_file = (
                    self.xycurve_dict.get(xycurve_name).get("csv_file") == "True"
                )
                self.checkbox_has_headers.setEnabled(use_external_file)
                self.label_external_file_column.setEnabled(use_external_file)
                self.combo_column.setEnabled(use_external_file)
                self.checkbox_external_file.setChecked(use_external_file)
                self.edit_external_file_path.setText("")
                self.edit_external_file_path.setEnabled(use_external_file)
                self.edit_mult.setReadOnly(use_external_file)

                # Process xycurve parameters
                for par in self.xycurve_pars:
                    par_value = self.xycurve_dict.get(xycurve_name).get(par)
                    if par_value:
                        if isinstance(self.xycurve_pars.get(par), QtWidgets.QLineEdit):
                            self.xycurve_pars.get(par).setText(f"{par_value}")
                            self.xycurve_pars.get(par).setStyleSheet("color: black;")

        elif obj_list == self.list_tshapes:
            if obj_list.currentItem():
                tshape_name = obj_list.currentItem().text()

                # Process xycurve parameters
                for par in self.tshape_pars:
                    par_value = self.tshape_dict.get(tshape_name).get(par)
                    if par_value:
                        if isinstance(self.tshape_pars.get(par), QtWidgets.QLineEdit):
                            self.tshape_pars.get(par).setText(f"{par_value}")
                            self.tshape_pars.get(par).setStyleSheet("color: black;")

        self.edit_mult.setCursorPosition(0)

    def radio_button_status(self, obj_type):
        if obj_type == "linecode":
            if self.radio_matrix.isChecked():
                for param_editbox in self.linecode_pars.get("symmetrical").values():
                    param_editbox.setEnabled(False)
                for param_editbox in self.linecode_pars.get("matrix").values():
                    param_editbox.setEnabled(True)
            elif self.radio_symmetrical.isChecked():
                for param_editbox in self.linecode_pars.get("symmetrical").values():
                    param_editbox.setEnabled(True)
                for param_editbox in self.linecode_pars.get("matrix").values():
                    param_editbox.setEnabled(False)

    def parameter_pending_save(self, _, list_widget):
        if list_widget == self.list_linecodes:
            if self.radio_symmetrical.isChecked():
                mode = "symmetrical"
                not_mode = "matrix"
                radio = self.radio_symmetrical
                not_radio = self.radio_matrix
            elif self.radio_matrix.isChecked():
                mode = "matrix"
                not_mode = "symmetrical"
                radio = self.radio_matrix
                not_radio = self.radio_symmetrical
            if not (
                self.linecodes_dict.get(list_widget.currentItem().text()).get("mode")
                == mode
            ):
                radio.setStyleSheet("color: red;")
                not_radio.setStyleSheet("color: black;")
            else:
                radio.setStyleSheet("color: black;")
                not_radio.setStyleSheet("color: black;")
            for param, widget in self.linecode_pars.get(not_mode).items():
                widget.setStyleSheet("color: black;")

            pending = []
            for param, widget in self.linecode_pars.get(mode).items():
                current_value = self.linecodes_dict.get(
                    list_widget.currentItem().text()
                ).get(param)
                if not widget.text() == current_value:
                    widget.setStyleSheet("color: red;")
                    pending.append(True)
                else:
                    widget.setStyleSheet("color: black;")
                    pending.append(False)
            if any(pending):
                self.button_linecode_save.setEnabled(True)
            else:
                self.button_linecode_save.setEnabled(False)

        elif list_widget == self.list_loadshapes:
            pending = []
            for param, widget in self.loadshape_pars.items():
                current_value = self.loadshape_dict.get(
                    list_widget.currentItem().text()
                ).get(param)
                if isinstance(widget, QtWidgets.QComboBox):
                    current_text = widget.currentText()
                elif isinstance(widget, QtWidgets.QCheckBox):
                    if not widget == self.checkbox_external_file:
                        current_text = f"{widget.isChecked()}"
                    else:
                        current_text = current_value
                else:
                    current_text = widget.text()

                if not current_text == current_value:
                    widget.setStyleSheet("color: red;")
                    pending.append(True)
                else:
                    widget.setStyleSheet("color: black;")
                    pending.append(False)

            if any(pending) and not self.edit_mult.text() == "File not found.":
                self.button_loadshape_save.setEnabled(True)
            else:
                self.button_loadshape_save.setEnabled(False)

        elif list_widget == self.list_xycurves:
            pending = []
            for param, widget in self.xycurve_pars.items():
                current_value = self.xycurve_dict.get(
                    list_widget.currentItem().text()
                ).get(param)
                current_text = widget.text()

                if not current_text == current_value:
                    widget.setStyleSheet("color: red;")
                    pending.append(True)
                else:
                    widget.setStyleSheet("color: black;")
                    pending.append(False)

            if any(pending):
                self.button_xycurve_save.setEnabled(True)
            else:
                self.button_xycurve_save.setEnabled(False)

        elif list_widget == self.list_tshapes:
            pending = []
            for param, widget in self.tshape_pars.items():
                current_value = self.tshape_dict.get(
                    list_widget.currentItem().text()
                ).get(param)
                current_text = widget.text()

                if not current_text == current_value:
                    widget.setStyleSheet("color: red;")
                    pending.append(True)
                else:
                    widget.setStyleSheet("color: black;")
                    pending.append(False)

            if any(pending):
                self.button_tshape_save.setEnabled(True)
            else:
                self.button_tshape_save.setEnabled(False)

    def new_object(self, obj_type):
        for k in range(10000):
            if k == 0:
                new_name = "Default"
            else:
                new_name = "Default" + str(k)

            if obj_type == "linecode":
                if self.list_linecodes.findItems(new_name, QtCore.Qt.MatchFixedString):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.linecodes_dict.update(
                        {new_name: self.get_obj_defaults("linecode")}
                    )
                    self.update_lists_with_names()
                    self.list_linecodes.setCurrentItem(
                        self.list_linecodes.findItems(
                            new_name, QtCore.Qt.MatchFixedString
                        )[0]
                    )
                    break
            elif obj_type == "loadshape":
                if self.list_loadshapes.findItems(new_name, QtCore.Qt.MatchFixedString):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.loadshape_dict.update(
                        {new_name: self.get_obj_defaults("loadshape")}
                    )
                    self.update_lists_with_names()
                    self.list_loadshapes.setCurrentItem(
                        self.list_loadshapes.findItems(
                            new_name, QtCore.Qt.MatchFixedString
                        )[0]
                    )
                    break
            elif obj_type == "xycurve":
                if self.list_xycurves.findItems(new_name, QtCore.Qt.MatchFixedString):
                    # If the new name already exists, count k+1
                    pass
                else:
                    self.xycurve_dict.update(
                        {new_name: self.get_obj_defaults("xycurve")}
                    )
                    self.update_lists_with_names()
                    self.list_xycurves.setCurrentItem(
                        self.list_xycurves.findItems(new_name, QtCore.Qt.MatchExactly)[
                            0
                        ]
                    )
                    break
            elif obj_type == "tshape":
                if self.list_tshapes.findItems(new_name, QtCore.Qt.MatchFixedString):
                    # If the new name already exists, count k+1
                    pass
                else:
                    self.tshape_dict.update({new_name: self.get_obj_defaults("tshape")})
                    self.update_lists_with_names()
                    self.list_tshapes.setCurrentItem(
                        self.list_tshapes.findItems(new_name, QtCore.Qt.MatchExactly)[0]
                    )
                    break

    def copy_object(self, obj_type):
        if obj_type == "linecode":
            if self.list_linecodes.currentItem():
                selected_object = self.list_linecodes.currentItem()
        elif obj_type == "loadshape":
            if self.list_loadshapes.currentItem():
                selected_object = self.list_loadshapes.currentItem()
        elif obj_type == "xycurve":
            if self.list_xycurves.currentItem():
                selected_object = self.list_xycurves.currentItem()
        elif obj_type == "tshape":
            if self.list_tshapes.currentItem():
                selected_object = self.list_tshapes.currentItem()

        for k in range(10000):
            if k == 0:
                new_name = selected_object.text() + "_copy"
            else:
                new_name = selected_object.text() + "_copy" + str(k)

            if obj_type == "linecode":
                if self.list_linecodes.findItems(new_name, QtCore.Qt.MatchExactly):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.linecodes_dict.update(
                        {new_name: self.linecodes_dict.get(selected_object.text())}
                    )
                    self.update_lists_with_names()
                    self.list_linecodes.setCurrentItem(
                        self.list_linecodes.findItems(new_name, QtCore.Qt.MatchExactly)[
                            0
                        ]
                    )
                    break
            elif obj_type == "loadshape":
                if self.list_loadshapes.findItems(new_name, QtCore.Qt.MatchExactly):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.loadshape_dict.update(
                        {new_name: self.loadshape_dict.get(selected_object.text())}
                    )
                    self.update_lists_with_names()
                    self.list_loadshapes.setCurrentItem(
                        self.list_loadshapes.findItems(
                            new_name, QtCore.Qt.MatchExactly
                        )[0]
                    )
                    break
            elif obj_type == "xycurve":
                if self.list_xycurves.findItems(new_name, QtCore.Qt.MatchExactly):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.xycurve_dict.update(
                        {new_name: self.xycurve_dict.get(selected_object.text())}
                    )
                    self.update_lists_with_names()
                    self.list_xycurves.setCurrentItem(
                        self.list_xycurves.findItems(new_name, QtCore.Qt.MatchExactly)[
                            0
                        ]
                    )
                    break
            elif obj_type == "tshape":
                if self.list_tshapes.findItems(new_name, QtCore.Qt.MatchExactly):
                    # If the new name already exists, count k + 1
                    pass
                else:
                    self.tshape_dict.update(
                        {new_name: self.tshape_dict.get(selected_object.text())}
                    )
                    self.update_lists_with_names()
                    self.list_tshapes.setCurrentItem(
                        self.list_tshapes.findItems(new_name, QtCore.Qt.MatchExactly)[0]
                    )
                    break

    def rename_object_step1(self, list_item):
        # Save current name
        self.old_listitem_name = list_item.text()
        self.changing_listitem = list_item

    def rename_object_step2(self, new_name):
        # Get the new name after the itemdelegate data is commited
        # Runs twice when Enter is pressed, which may lead to crashes when warnings are shown if not a separate step
        self.new_listitem_name = new_name

    def rename_object_step3(self, obj_type):
        new_name = self.new_listitem_name
        # Ignore if returning to original name
        if self.new_listitem_name == self.old_listitem_name:
            print("restoring, returning")
            return

        # Check if name already exists
        duplicate = False
        if obj_type == "linecode":
            for row in range(self.list_linecodes.count()):
                current_item = self.list_linecodes.item(row)
                if (
                    not current_item == self.changing_listitem
                    and current_item.text().lower() == new_name.lower()
                ):
                    duplicate = True
        elif obj_type == "loadshape":
            for row in range(self.list_loadshapes.count()):
                current_item = self.list_loadshapes.item(row)
                if (
                    not current_item == self.changing_listitem
                    and current_item.text().lower() == new_name.lower()
                ):
                    duplicate = True
        elif obj_type == "xycurve":
            for row in range(self.list_xycurves.count()):
                current_item = self.list_xycurves.item(row)
                if (
                    not current_item == self.changing_listitem
                    and current_item.text().lower() == new_name.lower()
                ):
                    duplicate = True
        elif obj_type == "tshape":
            for row in range(self.list_tshapes.count()):
                current_item = self.list_tshapes.item(row)
                if (
                    not current_item == self.changing_listitem
                    and current_item.text().lower() == new_name.lower()
                ):
                    duplicate = True

        if duplicate:
            msgbox_dup = QtWidgets.QMessageBox()
            msgbox_dup.warning(self, "Invalid name", "Duplicate name")
            if self.changing_listitem:
                self.changing_listitem.setText(self.old_listitem_name)
            return

        # Look for invalid character in the new name
        for c in new_name:
            if c not in self.valid_characters:
                msgbox_invchar = QtWidgets.QMessageBox(self)
                msgbox_invchar.warning(
                    self, "Invalid name", "The object name contains invalid characters"
                )
                self.changing_listitem.setText(self.old_listitem_name)
                return

        if obj_type == "linecode":
            self.linecodes_dict.update(
                {new_name: self.linecodes_dict.pop(self.old_listitem_name)}
            )
        elif obj_type == "loadshape":
            self.loadshape_dict.update(
                {new_name: self.loadshape_dict.pop(self.old_listitem_name)}
            )
        elif obj_type == "xycurve":
            self.xycurve_dict.update(
                {new_name: self.xycurve_dict.pop(self.old_listitem_name)}
            )
        elif obj_type == "tshape":
            self.tshape_dict.update(
                {new_name: self.tshape_dict.pop(self.old_listitem_name)}
            )

    def delete_object(self, list_widget):
        msgbox = QtWidgets.QMessageBox()
        selected_item_name = list_widget.currentItem().text()
        ans = msgbox.question(
            self,
            "Remove",
            f"Are you sure you want to remove {selected_item_name}?",
            msgbox.Yes | msgbox.No,
        )
        if ans == msgbox.Yes:
            list_widget.takeItem(list_widget.currentRow())

            if self.obj_type == "linecode":
                self.linecodes_dict.pop(selected_item_name)
            elif self.obj_type == "loadshape":
                self.loadshape_dict.pop(selected_item_name)
            elif self.obj_type == "xycurve":
                self.xycurve_dict.pop(selected_item_name)
            elif self.obj_type == "tshape":
                self.tshape_dict.pop(selected_item_name)

    def save_parameters(self, obj_type):
        new_param_values = {}

        if obj_type == "linecode":
            mode = "symmetrical" if self.radio_symmetrical.isChecked() else "matrix"
            for param_name, param_widget in self.linecode_pars.get(mode).items():
                new_param_values.update({param_name: param_widget.text()})
            new_param_values.update({"mode": mode})

            self.linecodes_dict.update(
                {self.list_linecodes.currentItem().text(): new_param_values}
            )

            self.radio_matrix.setStyleSheet("color: black;")
            self.radio_symmetrical.setStyleSheet("color: black;")
            for param, widget in self.linecode_pars.get("symmetrical").items():
                widget.setStyleSheet("color: black;")
            for param, widget in self.linecode_pars.get("matrix").items():
                widget.setStyleSheet("color: black;")
            self.button_linecode_save.setDisabled(True)

        if obj_type == "loadshape":
            for param_name, param_widget in self.loadshape_pars.items():
                if isinstance(param_widget, QtWidgets.QComboBox):
                    new_param_values.update({param_name: param_widget.currentText()})
                elif isinstance(param_widget, QtWidgets.QCheckBox):
                    new_param_values.update({param_name: str(param_widget.isChecked())})
                else:
                    new_param_values.update({param_name: param_widget.text()})

            self.loadshape_dict.update(
                {self.list_loadshapes.currentItem().text(): new_param_values}
            )

            for param, widget in self.loadshape_pars.items():
                widget.setStyleSheet("color: black;")
            self.button_loadshape_save.setDisabled(True)

        if obj_type == "xycurve":
            for param_name, param_widget in self.xycurve_pars.items():
                new_param_values.update({param_name: param_widget.text()})

            self.xycurve_dict.update(
                {self.list_xycurves.currentItem().text(): new_param_values}
            )

            for param, widget in self.xycurve_pars.items():
                widget.setStyleSheet("color: black;")
            self.button_xycurve_save.setDisabled(True)

        if obj_type == "tshape":
            for param_name, param_widget in self.tshape_pars.items():
                new_param_values.update({param_name: param_widget.text()})

            self.tshape_dict.update(
                {self.list_tshapes.currentItem().text(): new_param_values}
            )

            for param, widget in self.tshape_pars.items():
                widget.setStyleSheet("color: black;")
            self.button_tshape_save.setDisabled(True)

    def cap_phases(self):
        _translate = QtCore.QCoreApplication.translate
        if not str(self.edit_phases.text()) == "":
            if int(self.edit_phases.text()) > 3:
                self.edit_phases.setText("3")

            elif int(self.edit_phases.text()) < 1:
                self.edit_phases.setText("1")

            if int(self.edit_phases.text()) == 1:
                self.label_cmatrix.setText(_translate("objects", "C1"))
                self.label_xmatrix.setText(_translate("objects", "X1"))
                self.label_rmatrix.setText(_translate("objects", "R1"))
            else:
                self.label_cmatrix.setText(_translate("objects", "cmatrix"))
                self.label_xmatrix.setText(_translate("objects", "xmatrix"))
                self.label_rmatrix.setText(_translate("objects", "rmatrix"))

    def return_updated_dict(self):
        msgbox = QtWidgets.QMessageBox()
        ans = msgbox.question(
            self,
            "Save changes",
            f"Are you sure you want to save the new parameters?"
            f" Changes cannot be undone.",
            msgbox.Yes | msgbox.No,
        )

        if ans == msgbox.Yes:
            self.obj_dicts.update(
                {
                    "linecodes": self.linecodes_dict,
                    "loadshapes": self.loadshape_dict,
                    "xycurves": self.xycurve_dict,
                    "tshapes": self.tshape_dict,
                }
            )
            self.accept()

    def update_csv_parameters(self):
        loadshape_name = self.list_loadshapes.currentItem().text()
        use_external_file = (
            self.loadshape_dict.get(loadshape_name).get("csv_file") == "True"
        )
        if use_external_file:
            external_file_path = self.loadshape_dict.get(loadshape_name).get("csv_path")

            headers = "True" if self.checkbox_has_headers.isChecked() else "False"

            try:
                with open(external_file_path, "r", encoding="utf-8-sig") as f:
                    if headers == "True":
                        df = pd.read_csv(f)
                    else:
                        df = pd.read_csv(f, header=None)
                    df.fillna(0)
                    columns = [str(n + 1) for n in range(len(df.columns))]

                current_selected_combo = self.combo_column.currentText()
                self.combo_column.blockSignals(True)
                self.combo_column.clear()
                self.combo_column.addItems(columns)
                if current_selected_combo in columns:
                    self.combo_column.setCurrentText(current_selected_combo)

                column = self.combo_column.currentText()
                self.combo_column.blockSignals(False)

                datapoints, columns = self.get_points_from_csv(
                    external_file_path, headers, column
                )

                self.edit_mult.setText(str(datapoints))
                self.edit_mult.setCursorPosition(0)
                self.loadshape_dict.get(loadshape_name)["mult"] = str(datapoints)

                self.parameter_pending_save(None, self.list_loadshapes)
                if hasattr(self, "loadshape_subplot"):
                    self.update_plot(self.loadshape_subplot)

            except FileNotFoundError:
                self.edit_mult.setText("File not found.")

            self.test_csv_files()

    def test_csv_files(self):
        """Helps when sharing Typhoon OpenDSS models."""

        not_found = []
        bg_color = QtGui.QColor()
        self.button_loadshapes_new_csv_folder.setVisible(False)

        for idx in range(self.list_loadshapes.count()):
            list_item = self.list_loadshapes.item(idx)
            loadshape_name = list_item.text()
            bg_color.setNamedColor("#FFFFFF")
            use_external_file = (
                self.loadshape_dict.get(loadshape_name).get("csv_file") == "True"
            )
            if use_external_file:
                csv_path = self.loadshape_dict.get(loadshape_name).get("csv_path")
                if not pathlib.Path(csv_path).is_file():
                    not_found.append(loadshape_name)
                    bg_color.setNamedColor("#FFCCCC")
                    self.button_loadshapes_new_csv_folder.setVisible(True)
            list_item.setBackground(bg_color)

        self.list_loadshapes_not_found = not_found

    def fix_csv_base_folder(self):
        fixed_loadshapes = {}

        folder_dialog = QtWidgets.QFileDialog()
        folder_path = str(
            folder_dialog.getExistingDirectory(self, "Select the CSV files folder")
        )
        if folder_path:
            for loadshape_name in self.list_loadshapes_not_found:
                old_csv_path = self.loadshape_dict.get(loadshape_name).get("csv_path")
                csv_name = pathlib.Path(old_csv_path).name
                new_csv_path = pathlib.Path(folder_path).joinpath(csv_name)
                if new_csv_path.is_file():
                    fixed_loadshapes.update({loadshape_name: str(new_csv_path)})

        if len(fixed_loadshapes) > 0:
            msg = (
                f"Found {len(fixed_loadshapes)} of {len(self.list_loadshapes_not_found)}"
                f"missing files in the "
                f"specified folder.\n\nSave the new path to the loadshapes?"
            )
            msgbox = QtWidgets.QMessageBox()
            ans = msgbox.question(self, "Save changes", msg, msgbox.Ok | msgbox.Cancel)

            if ans == msgbox.Ok:
                for loadshape_name, new_path in fixed_loadshapes.items():
                    self.loadshape_dict.get(loadshape_name)["csv_path"] = str(new_path)
                self.update_parameters_from_dict(self.list_loadshapes)
                self.update_csv_parameters()

        else:
            msgbox = QtWidgets.QMessageBox()
            msgbox.setIcon(QtWidgets.QMessageBox.Question)
            msgbox.setText(
                f"Couldn't find any CSV files in the selected folder with the names defined on the loadshapes."
            )
            msgbox.setWindowTitle("No files found")
            msgbox.addButton("OK", QtWidgets.QMessageBox.YesRole)

            msgbox.exec()

    def get_points_from_csv(self, loaded_file_path, headers=None, column=None):
        try:
            with open(loaded_file_path, "r", encoding="utf-8-sig") as f:
                df = pd.read_csv(f)
                df = df.fillna(0)
                if headers and column:
                    if not headers == "True":
                        f.seek(0)
                        df = pd.read_csv(f, header=None)
                        df = df.fillna(0)
                    datapoints = list(df.iloc[:, int(column) - 1])
                    columns = [str(n + 1) for n in range(len(df.columns))]
                    return datapoints, columns
                else:
                    hc_dialog = objects_header_and_column.HeaderAndColumn(df.columns)
                    if hc_dialog.exec():
                        if not hc_dialog.has_headers:
                            f.seek(0)
                            df = pd.read_csv(f, header=None)
                            df = df.fillna(0)
                        datapoints = list(
                            df.iloc[:, int(hc_dialog.selected_column) - 1]
                        )

                    return (
                        datapoints,
                        hc_dialog.has_headers,
                        hc_dialog.selected_column,
                        df.columns,
                    )

        except FileNotFoundError:
            self.edit_mult.setText("File not found.")
            return ("File not found.", ["1"])

    def add_from_file(self, obj_type):
        if obj_type == "linecode" or obj_type == "loadshape":
            filter = "(*.csv *.dss);"
            file_name = QtWidgets.QFileDialog()
            file_name.setFileMode(QtWidgets.QFileDialog.ExistingFile)
            if self.mdl:
                located_file = file_name.getOpenFileName(
                    self, "Select a file", self.mdl.get_model_file_path(), filter=filter
                )
            else:
                located_file = file_name.getOpenFileName(
                    self, "Select a file", "C:/", filter=filter
                )

            if located_file[0]:
                duplicate = False
                csv_loaded = False
                if obj_type == "linecode":
                    obj_dict = self.linecodes_dict
                    obj_list = self.list_linecodes
                    added_items = dss_parser.parse_linecodes(located_file[0])
                    if added_items:
                        for linecode in list(added_items.keys()):
                            if self.list_linecodes.findItems(
                                linecode, QtCore.Qt.MatchFixedString
                            ):
                                duplicate = True
                elif obj_type == "loadshape":
                    obj_dict = self.loadshape_dict
                    obj_list = self.list_loadshapes
                    if located_file[0][-3:].lower() == "dss":
                        added_items = dss_parser.parse_loadshapes(
                            located_file[0], from_gui=True
                        )
                    elif located_file[0][-3:].lower() == "csv":
                        added_items = None
                        csv_loaded = True
                    if added_items:
                        for loadshape in list(added_items.keys()):
                            if self.list_loadshapes.findItems(
                                loadshape, QtCore.Qt.MatchFixedString
                            ):
                                duplicate = True

                if added_items:
                    if duplicate:
                        msgbox = QtWidgets.QMessageBox()
                        msgbox.setIcon(QtWidgets.QMessageBox.Question)
                        msgbox.setText(
                            "The selected file contains LineCodes with names matching existing ones.\n\n"
                            "Select Replace to update the parameter values from the selected file.\n\n"
                            "Select Keep to add the new LineCodes with a different name."
                        )
                        msgbox.setWindowTitle("Duplicate names detected")
                        replace_btn = msgbox.addButton(
                            "Replace", QtWidgets.QMessageBox.YesRole
                        )
                        keep_btn = msgbox.addButton(
                            "Keep", QtWidgets.QMessageBox.NoRole
                        )
                        cancel_btn = msgbox.addButton(
                            "Cancel", QtWidgets.QMessageBox.RejectRole
                        )

                        msgbox.exec()

                        if msgbox.clickedButton() == replace_btn:
                            obj_dict.update(added_items)
                            self.update_lists_with_names()
                        elif msgbox.clickedButton() == keep_btn:
                            for item in list(added_items.keys()):
                                for k in range(10000):
                                    if k == 0:
                                        new_name = item
                                    else:
                                        new_name = item + "-" + str(k)
                                    if obj_list.findItems(
                                        new_name, QtCore.Qt.MatchFixedString
                                    ):
                                        # If the new name already exists, count k + 1
                                        pass
                                    else:
                                        obj_dict.update({new_name: added_items[item]})
                                        break
                            self.update_lists_with_names()
                        elif msgbox.clickedButton() == cancel_btn:
                            print("Cancel")
                    else:
                        if obj_type == "linecode":
                            self.linecodes_dict.update(added_items)
                            self.update_lists_with_names()
                            self.list_linecodes.setCurrentItem(
                                self.list_linecodes.findItems(
                                    list(added_items.keys())[0],
                                    QtCore.Qt.MatchFixedString,
                                )[0]
                            )
                        elif obj_type == "loadshape":
                            self.loadshape_dict.update(added_items)
                            self.update_lists_with_names()
                            self.list_loadshapes.setCurrentItem(
                                self.list_loadshapes.findItems(
                                    list(added_items.keys())[0],
                                    QtCore.Qt.MatchFixedString,
                                )[0]
                            )
                elif csv_loaded:
                    from pathlib import Path

                    points, headers, column, columns = self.get_points_from_csv(
                        located_file[0]
                    )

                    for k in range(10000):
                        if k == 0:
                            new_name = f"{Path(located_file[0]).stem}"
                        else:
                            new_name = f"{Path(located_file[0]).stem}-" + str(k)
                        if obj_list.findItems(new_name, QtCore.Qt.MatchFixedString):
                            # If the new name already exists, count k + 1
                            pass
                        else:
                            obj_dict.update(
                                {
                                    new_name: {
                                        "interval": "1",
                                        "npts": str(len(points)),
                                        "hour": "",
                                        "interval_unit": "h",
                                        "useactual": "False",
                                        "csv_file": "True",
                                        "csv_path": located_file[0],
                                        "headers": str(headers),
                                        "column": str(column),
                                    }
                                }
                            )
                            break

                    self.update_lists_with_names()
                    self.list_loadshapes.setCurrentItem(
                        self.list_loadshapes.findItems(
                            new_name, QtCore.Qt.MatchFixedString
                        )[0]
                    )

                else:
                    msgbox = QtWidgets.QMessageBox()
                    msgbox.setIcon(QtWidgets.QMessageBox.Question)
                    msgbox.setText(
                        f"Couldn't parse any {obj_type}s from the selected file."
                    )
                    msgbox.setWindowTitle("No items found,")
                    ok_btn = msgbox.addButton("OK", QtWidgets.QMessageBox.YesRole)

                    msgbox.exec()


if __name__ == "__main__":
    import sys
    import traceback

    app = QtWidgets.QApplication(sys.argv)
    app.setStyle("fusion")
    app.styleHints().setColorScheme(QtCore.Qt.ColorScheme.Light)
    bla = {
        "loadshapes": {
            "aaa": {
                "mode": "symmetrical",
                "r1": "0.01273",
                "r0": "0.3864",
                "x1": "0.9337e-3",
                "x0": "4.1264e-3",
                "c1": "12.74e-9",
                "c0": "7.751e-9",
            }
        }
    }

    mainwindow = GeneralObjects("loadshape")
    mainwindow.show()
    app.exec()
    print(mainwindow.obj_dicts)
