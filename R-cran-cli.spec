%define		fversion	%(echo %{version} |tr r -)
%define		modulename	cli
Summary:	Helpers for developing command line interfaces
Name:		R-cran-%{modulename}
Version:	3.6.5
Release:	1
License:	MIT
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	bb08a624eeaa431d766e15309fb59ee8
Patch0:		R-cran-cli-shebang.patch
URL:		https://cran.r-project.org/package=%{modulename}
BuildRequires:	R
BuildRequires:	R-cran-glue
BuildRequires:	R-cran-fansi
Requires:	R
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Helpers for developing command line interfaces.

%prep
%setup -q -c
%patch -P0 -p0

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
