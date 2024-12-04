from domain.models import Log
from urllib.parse import urlparse
import apache_log_parser

log_format = '%v %h %l %u %t "%m %r" %>s %b "%{Referer}i" "%{User-Agent}i"'
parser = apache_log_parser.make_parser(log_format)

