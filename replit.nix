# определяет пакеты и инструменты, необходимые для запуска
{ pkgs }: {
  deps = [
    pkgs.replitPackages.prybar-python310
    pkgs.replitPackages.stderred
  ];
}