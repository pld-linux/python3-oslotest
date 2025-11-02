#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

Summary:	Oslo test framework
Summary(pl.UTF-8):	Szkielet testów Oslo
Name:		python3-oslotest
Version:	5.0.1
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/oslotest/
Source0:	https://files.pythonhosted.org/packages/source/o/oslotest/oslotest-%{version}.tar.gz
# Source0-md5:	d617f15e3acaf7531ed11dc7c343a57e
URL:		https://pypi.org/project/oslotest/
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	python3-pbr >= 2.0.0
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	python3-debtcollector >= 1.2.0
BuildRequires:	python3-fixtures >= 3.0.0
BuildRequires:	python3-oslo.config >= 5.2.0
BuildRequires:	python3-stestr >= 2.0.0
BuildRequires:	python3-subunit >= 1.0.0
BuildRequires:	python3-testtools >= 2.2.0
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	python3-openstackdocstheme >= 2.2.0
BuildRequires:	python3-oslo.config >= 5.2.0
BuildRequires:	python3-reno >= 3.1.0
BuildRequires:	python3-sphinxcontrib-apidoc >= 0.2.0
BuildRequires:	sphinx-pdg-3 >= 2.0.0
%endif
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The Oslo Test framework provides common fixtures, support for
debugging, and better support for mocking results.

%description -l pl.UTF-8
Szkielet testów Oslo dostarcza wspólne wyposażenie, obsługę śledzenia
oraz lepsze wsparcie atrap wyników.

%package apidocs
Summary:	API documentation for Python oslotest module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona oslotest
Group:		Documentation

%description apidocs
API documentation for Python oslotest module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona oslotest.

%prep
%setup -q -n oslotest-%{version}

%build
%py3_build

%if %{with tests}
stestr-3 run
%endif

%if %{with doc}
sphinx-build-3 -b html doc/source doc/build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%{__rm} -r $RPM_BUILD_ROOT%{py3_sitescriptdir}/oslotest/tests

for f in oslo_debug_helper oslo_run_cross_tests oslo_run_pre_release_tests ; do
	%{__mv} $RPM_BUILD_ROOT%{_bindir}/$f $RPM_BUILD_ROOT%{_bindir}/${f}-3
	ln -sf $f-3 $RPM_BUILD_ROOT%{_bindir}/${f}
done

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog README.rst
%attr(755,root,root) %{_bindir}/oslo_debug_helper-3
%attr(755,root,root) %{_bindir}/oslo_run_cross_tests-3
%attr(755,root,root) %{_bindir}/oslo_run_pre_release_tests-3
%{_bindir}/oslo_debug_helper
%{_bindir}/oslo_run_cross_tests
%{_bindir}/oslo_run_pre_release_tests
%{py3_sitescriptdir}/oslotest
%{py3_sitescriptdir}/oslotest-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/build/html/{_static,contributor,install,reference,user,*.html,*.js}
%endif
