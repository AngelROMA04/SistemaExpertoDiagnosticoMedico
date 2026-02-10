% diagnostico.pl
% --------------------------------------------------
% Motor de diagnóstico basado en la KB de enfermedades

:- [kb_enfermedades].   % carga la base de conocimiento
:- dynamic sintoma_paciente/1.
:- dynamic signo_paciente/1.

% --------------------------------------------------
% Limpiar hechos del paciente (útil entre ejecuciones)
clear_paciente :-
    retractall(sintoma_paciente(_)),
    retractall(signo_paciente(_)).

% --------------------------------------------------
% score_enfermedad/2
%   score_enfermedad(IdEnfermedad, ScoreTotal).
%
% ScoreTotal = combinación de:
%   - fracción de síntomas que coinciden
%   - fracción de signos que coinciden

score_enfermedad(E, ScoreFinal) :-
    % ---- Síntomas ----
    findall(S, tiene_sintoma(E, S), ListaSintBruta),
    sort(ListaSintBruta, ListaSint),           % quitar duplicados
    length(ListaSint, TotalSint),

    findall(S, (sintoma_paciente(S), tiene_sintoma(E, S)), CoincSintBruta),
    sort(CoincSintBruta, CoincSint),
    length(CoincSint, NumCoincSint),

    ( TotalSint > 0
    -> ScoreSint is NumCoincSint / TotalSint
    ;  ScoreSint is 0.0
    ),

    % ---- Signos ----
    findall(G, tiene_signo(E, G), ListaSignBruta),
    sort(ListaSignBruta, ListaSign),
    length(ListaSign, TotalSign),

    findall(G, (signo_paciente(G), tiene_signo(E, G)), CoincSignBruta),
    sort(CoincSignBruta, CoincSign),
    length(CoincSign, NumCoincSign),

    ( TotalSign > 0
    -> ScoreSign is NumCoincSign / TotalSign
    ;  ScoreSign is 0.0
    ),

    % ---- Combinar con pesos ----
    PesoSint = 1.0,
    PesoSign = 2.0,
    Den is PesoSint + PesoSign,
    ScoreFinal is (PesoSint*ScoreSint + PesoSign*ScoreSign) / Den.

% --------------------------------------------------
% main/0:
%   Recorre todas las enfermedades y, si el score > 0,
%   imprime un hecho resultado(IdEnfermedad, Score).

main :-
    findall(E, enfermedad(E, _), Enfermedades),
    forall(
        member(E, Enfermedades),
        (
            score_enfermedad(E, Score),
            (   Score > 0.0
            ->  format('resultado(~w,~2f).~n', [E, Score])
            ;   true
            )
        )
    ).
