Name:		python-parse
Version:	1.22.4
Release:	1
Source0:	https://files.pythonhosted.org/packages/source/p/parse/parse-%{version}.tar.gz
Summary:	parse() is the opposite of format()
URL:		https://pypi.org/project/parse/
License:	MIT
Group:		Development/Python
BuildRequires:	python
BuildRequires:  python%{pyver}dist(pip)
BuildRequires:  python%{pyver}dist(setuptools)
BuildRequires:  python%{pyver}dist(python-distutils-extra)
BuildSystem:	python
BuildArch:	noarch

%description
parse() is the opposite of format()

%files
%{py_sitedir}/parse
%{py_sitedir}/parse-*.*-info
