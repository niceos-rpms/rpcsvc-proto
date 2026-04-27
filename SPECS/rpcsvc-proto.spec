Name:           rpcsvc-proto
Version:        1.4.4
Release:        1%{?dist}
Summary:        Protocols and data type definitions for remote procedure calls
Summary(ru):    Протоколы и определения типов данных для удалённых вызовов процедур

License:        BSD-3-Clause
URL:            https://github.com/thkukuk/rpcsvc-proto
Source0:        https://github.com/thkukuk/rpcsvc-proto/releases/download/v1.4.4/rpcsvc-proto-1.4.4.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       rpcgen = %{version}-%{release}

%description
rpcsvc-proto provides RPC protocol definitions and related header files (proto.x
sources) originally shipped with the SunRPC implementation. These definitions
are used to build and maintain software that relies on RPC interfaces.

%description -l ru
rpcsvc-proto содержит определения RPC-протоколов и связанные заголовочные файлы
(исходники proto.x), исторически поставлявшиеся с реализацией SunRPC. Эти
определения используются для разработки и поддержки программ, использующих RPC.

%package        devel
Summary:        Development headers for RPC protocol definitions
Summary(ru):    Заголовочные файлы для разработки с RPC-определениями
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains header files with RPC service definitions
needed to build applications that include rpcsvc headers.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы с определениями RPC-сервисов,
необходимые для сборки приложений, использующих заголовки rpcsvc.

%prep
%autosetup

%build
if [ "%{_host}" != "%{_build}" ]; then
  # RU: При кросс-сборке используем нативный rpcgen на стадии генерации.
  # EN: When cross-building, use the native rpcgen at generation time.
  sed -i 's#$(top_builddir)/rpcgen/##' rpcsvc/Makefile.am
fi
autoreconf -fi

%configure
%make_build

%install
%make_install

%files
%{_bindir}/rpcgen
%{_mandir}/man1/*

%files -n %{name}-devel
%dir %{_includedir}/rpcsvc
%{_includedir}/rpcsvc/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.4.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
