# SPDX-FileCopyrightText: 2015-present William Schoenell <wschoenell@gmail.com>
# SPDX-License-Identifier: GPL-2.0-or-later

import io
import os

import lxml.etree
import xmltodict

PAYLOAD_FILE = os.path.join(os.path.dirname(__file__), "payload.xml")


def _read_payload():
    with open(PAYLOAD_FILE, "rb") as fp:
        return fp.read()


def test_parse_payload_lxml():
    data = _read_payload()
    root = lxml.etree.parse(io.BytesIO(data)).getroot()
    assert root.attrib["ivorn"].startswith("ivo://nasa.gsfc.gcn/MAXI")
    # Use xpath!
    ra = root.find(
        "./WhereWhen/ObsDataLocation/ObservationLocation/AstroCoords/Position2D/Value2/C1"
    )
    assert ra is not None
    packet_type = root.find("./What/Param[@name='Packet_Type']")
    assert packet_type.attrib["value"] == "136"


def test_parse_payload_xmltodict():
    data = _read_payload()
    root_dict = xmltodict.parse(data)
    assert "voe:VOEvent" in root_dict


def test_voeventlib_parse_and_render_html():
    from chimera_too.util import voevent2html
    from chimera_too.util.VOEventLib import Vutil

    data = _read_payload()
    v = Vutil.parseString(data)
    assert v.get_ivorn().startswith("ivo://nasa.gsfc.gcn/MAXI")
    assert v.get_role() == "test"

    wwd = Vutil.getWhereWhen(v)
    assert "longitude" in wwd and "latitude" in wwd

    html = voevent2html.format_to_string(v)
    assert html.startswith("<html>")
    assert "VOEvent" in html
