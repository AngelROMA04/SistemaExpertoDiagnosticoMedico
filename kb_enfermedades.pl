% kb_enfermedades.pl
% --------------------------------------------------
% Base de conocimiento de enfermedades/síntomas/signos
% IMPORTANTE: Los IDs de enfermedad deben coincidir con la BD.

:- dynamic enfermedad/2.
:- dynamic tiene_sintoma/2.
:- dynamic tiene_signo/2.

% enfermedad(IdEnfermedad, NombreHumano).
enfermedad(1, 'Resfriado común').
enfermedad(2, 'Influenza estacional').
enfermedad(3, 'Neumonía adquirida en la comunidad').
enfermedad(4, 'Gastroenteritis aguda infecciosa').
enfermedad(5, 'Diabetes mellitus tipo 2 descompensada').
enfermedad(6, 'Hipertensión arterial sistémica no controlada').
enfermedad(7, 'COVID-19 leve-moderado').

% --------------------------------------------------
% Síntomas como átomos normalizados (coinciden con Python):
% (Regla de normalización: minúsculas, sin acentos, solo letras/números/guiones bajos)
%
%   "Rinorrea"                         -> rinorrea
%   "Congestión nasal"                 -> congestion_nasal
%   "Dolor de garganta"                -> dolor_de_garganta
%   "Tos seca"                         -> tos_seca
%   "Tos productiva"                   -> tos_productiva
%   "Cefalea"                          -> cefalea
%   "Mialgias"                         -> mialgias
%   "Malestar general"                 -> malestar_general
%   "Fatiga"                           -> fatiga
%   "Disnea"                           -> disnea
%   "Dolor torácico al respirar"       -> dolor_toracico_al_respirar
%   "Náusea"                           -> nausea
%   "Vómito"                           -> vomito
%   "Diarrea"                          -> diarrea
%   "Dolor abdominal tipo cólico"      -> dolor_abdominal_tipo_colico
%   "Poliuria"                         -> poliuria
%   "Polidipsia"                       -> polidipsia
%   "Pérdida de peso no intencionada"  -> perdida_de_peso_no_intencionada
%   "Visión borrosa"                   -> vision_borrosa
%   "Palpitaciones"                    -> palpitaciones
%   "Mareo"                            -> mareo

% tiene_sintoma(IdEnfermedad, SintomaAtom).

% 1) Resfriado común
tiene_sintoma(1, rinorrea).
tiene_sintoma(1, congestion_nasal).
tiene_sintoma(1, dolor_de_garganta).
tiene_sintoma(1, tos_seca).
tiene_sintoma(1, cefalea).
tiene_sintoma(1, malestar_general).

% 2) Influenza estacional
tiene_sintoma(2, cefalea).
tiene_sintoma(2, mialgias).
tiene_sintoma(2, malestar_general).
tiene_sintoma(2, tos_seca).
tiene_sintoma(2, fatiga).

% 3) Neumonía adquirida en la comunidad
tiene_sintoma(3, tos_productiva).
tiene_sintoma(3, disnea).
tiene_sintoma(3, dolor_toracico_al_respirar).
tiene_sintoma(3, cefalea).
tiene_sintoma(3, malestar_general).

% 4) Gastroenteritis aguda infecciosa
tiene_sintoma(4, dolor_abdominal_tipo_colico).
tiene_sintoma(4, nausea).
tiene_sintoma(4, vomito).
tiene_sintoma(4, diarrea).
tiene_sintoma(4, malestar_general).
tiene_sintoma(4, fatiga).

% 5) Diabetes mellitus tipo 2 descompensada
tiene_sintoma(5, poliuria).
tiene_sintoma(5, polidipsia).
tiene_sintoma(5, perdida_de_peso_no_intencionada).
tiene_sintoma(5, vision_borrosa).
tiene_sintoma(5, fatiga).

% 6) Hipertensión arterial sistémica no controlada
tiene_sintoma(6, cefalea).
tiene_sintoma(6, mareo).
tiene_sintoma(6, palpitaciones).
tiene_sintoma(6, vision_borrosa).
tiene_sintoma(6, fatiga).

% 7) COVID-19 leve-moderado
tiene_sintoma(7, tos_seca).
tiene_sintoma(7, disnea).
tiene_sintoma(7, cefalea).
tiene_sintoma(7, mialgias).
tiene_sintoma(7, malestar_general).
tiene_sintoma(7, fatiga).
tiene_sintoma(7, dolor_de_garganta).

% --------------------------------------------------
% SIGNOS (mismos nombres que tu tabla, pero normalizados):
%
% Tabla original:
%   "Fiebre > 38 °C"                  -> fiebre_38_c
%   "Febrícula 37.5–38 °C"            -> febricula_37538_c
%   "Taquicardia"                     -> taquicardia
%   "Taquipnea"                       -> taquipnea
%   "Saturación de O2 baja (< 94 %)"  -> saturacion_de_o2_baja_94
%   "Presión arterial elevada"        -> presion_arterial_elevada
%   "Deshidratación clínica"          -> deshidratacion_clinica
%   "Dolor a la palpación abdominal"  -> dolor_a_la_palpacion_abdominal
%   "Estertores crepitantes"          -> estertores_crepitantes
%   "Hiperemia faríngea"              -> hiperemia_faringea
%   "Exudado faríngeo"                -> exudado_faringeo
%   "Índice de masa corporal elevado" -> indice_de_masa_corporal_elevado

% tiene_signo(IdEnfermedad, SignoAtom).

% 1) Resfriado común
tiene_signo(1, febricula_37538_c).
tiene_signo(1, hiperemia_faringea).

% 2) Influenza estacional
tiene_signo(2, fiebre_38_c).
tiene_signo(2, taquicardia).
tiene_signo(2, hiperemia_faringea).

% 3) Neumonía adquirida en la comunidad
tiene_signo(3, fiebre_38_c).
tiene_signo(3, taquipnea).
tiene_signo(3, estertores_crepitantes).
tiene_signo(3, saturacion_de_o2_baja_94).

% 4) Gastroenteritis aguda infecciosa
tiene_signo(4, febricula_37538_c).
tiene_signo(4, deshidratacion_clinica).
tiene_signo(4, dolor_a_la_palpacion_abdominal).

% 5) Diabetes mellitus tipo 2 descompensada
tiene_signo(5, deshidratacion_clinica).
tiene_signo(5, indice_de_masa_corporal_elevado).

% 6) Hipertensión arterial sistémica no controlada
tiene_signo(6, presion_arterial_elevada).
tiene_signo(6, taquicardia).
tiene_signo(6, indice_de_masa_corporal_elevado).

% 7) COVID-19 leve-moderado
tiene_signo(7, fiebre_38_c).
tiene_signo(7, febricula_37538_c).
tiene_signo(7, taquipnea).
tiene_signo(7, saturacion_de_o2_baja_94).
