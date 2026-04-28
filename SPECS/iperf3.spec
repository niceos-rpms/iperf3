Name:           iperf3
Version:        3.21
Release:        1%{?dist}
Summary:        Measurement tool for TCP/UDP bandwidth performance
Summary(ru):    Инструмент для измерения производительности TCP/UDP и пропускной способности

# RU: src/cjson.{c,h} и src/net.{c,h} — MIT; часть кода взята из dtoa; часть src/net.c — BSD-3-Clause-HP;
# RU: src/queue.h — BSD-3-Clause; src/units.{c,h} — NCSA; src/portable_endian.h — LicenseRef-Fedora-Public-Domain.
# EN: src/cjson.{c,h} and src/net.{c,h} — MIT; part of the code is from dtoa; part of src/net.c — BSD-3-Clause-HP;
# EN: src/queue.h — BSD-3-Clause; src/units.{c,h} — NCSA; src/portable_endian.h — LicenseRef-Fedora-Public-Domain.
License:        BSD-3-Clause-LBNL AND MIT AND dtoa AND BSD-3-Clause AND NCSA AND LicenseRef-Fedora-Public-Domain
URL:            https://github.com/esnet/iperf
Source0:        %{url}/archive/%{version}/iperf-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://git.niceos.ru/niceos/%{name}

BuildRequires:  gcc
BuildRequires:  libuuid-devel
BuildRequires:  lksctp-tools-devel
BuildRequires:  make
BuildRequires:  openssl-devel

%description
Iperf is a tool to measure maximum TCP bandwidth, allowing the tuning of
various parameters and UDP characteristics. Iperf reports bandwidth, delay
jitter, data-gram loss.

%description -l ru
Iperf — это инструмент для измерения максимальной пропускной способности TCP,
позволяющий настраивать различные параметры и характеристики UDP. Iperf
выводит данные о пропускной способности, вариации задержки и потере датаграмм.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки под %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для
разработки приложений, использующих %{name}.

%prep
%autosetup -n iperf-%{version} -p1

%build
%configure --disable-static
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' libtool
sed -i 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' libtool
%make_build

%install
%make_install -C src INSTALL_DIR="%{buildroot}%{_bindir}"

mkdir -p %{buildroot}%{_mandir}/man1
rm -f %{buildroot}%{_libdir}/libiperf.la

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%doc README.md LICENSE RELNOTES.md
%{_bindir}/iperf3
%attr(0755,root,root) %{_libdir}/libiperf.so.*
%{_mandir}/man1/iperf3.1.gz

%files devel
%{_includedir}/iperf_api.h
%{_libdir}/libiperf.so
%{_mandir}/man3/libiperf.3.gz

%changelog
* Sat Apr 18 2026 NiceOS Team <niceos@ncsgp.ru> - 3.21-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)