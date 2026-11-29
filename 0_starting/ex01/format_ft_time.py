import datetime as dt

now = dt.datetime.now()
since = dt.datetime(1970, 1, 1)

sec_diff = (now - since).total_seconds()
sec_diff_formated = format(sec_diff, ",.4f")

scientific_notation = "{:e}".format(sec_diff)

print("Seconds since January 1, 1970: " + str( sec_diff_formated ) + " or " + str( scientific_notation ) + " in scientific notation" )

print(now.strftime("%b %d %Y"))
