# SPDX-FileCopyrightText: 2015-present William Schoenell <wschoenell@gmail.com>
# SPDX-License-Identifier: GPL-2.0-or-later

from gcn import notice_types as n


def get_notice_types_dict():
    """
    :return: Dictionary with gcn types and values.
    """
    d = {}
    for k, v in n.__dict__.items():
        if isinstance(v, int):
            d[v] = k
    return d
