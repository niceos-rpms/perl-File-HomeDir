# RU: Опциональный запуск тестов.
# EN: Optional test execution.
%bcond_without check

Name:           perl-File-HomeDir
Version:        1.006
Release:        1%{?dist}
Summary:        Find your home and other directories on any platform
Summary(ru):    Поиск домашнего каталога пользователя и других директорий

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/File-HomeDir
Source0:        https://cpan.metacpan.org/authors/id/R/RE/REHSACK/File-HomeDir-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(File::Which)
%if %{with check}
BuildRequires:  perl(Test::More)
%endif

Requires:       perl
Requires:       perl(File::Which)

%{?perl_default_filter}

%description
File::HomeDir provides a cross-platform way to locate a user's home directory
and other common user-specific directories.

%description -l ru
File::HomeDir предоставляет кроссплатформенный способ определения домашнего
каталога пользователя и других распространённых пользовательских директорий.

%prep
%autosetup -n File-HomeDir-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%if %{with check}
%make_build test
%endif

%files -f %{name}.files
%license LICENSE*
%doc Changes* README*

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.006-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
